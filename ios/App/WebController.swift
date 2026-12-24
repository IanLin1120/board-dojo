import AVFoundation
import Photos
import UIKit
import WebKit
import CryptoKit

final class WebController: UIViewController, WKScriptMessageHandler, WKNavigationDelegate, WKUIDelegate {
    /// 這支裝置在本 App 裡的代號（打亂過，查不出是哪一支）；停權用
    static let dev: String = {
        guard let id = UIDevice.current.identifierForVendor?.uuidString else { return "" }
        return SHA256.hash(data: Data(("bdojo-dev|" + id).utf8)).prefix(8).map { String(format: "%02x", $0) }.joined()
    }()
    let haptics = Haptics()
    private let store = WebStore()
    private var web: WKWebView!
    private var link: String
    private var mode = 0            // 0 棋盤／首頁（手機直式、平板可轉）、1 橫式、2 直式
    private var light = true        // 狀態列要用深色字
    private var saveURL: URL?, saveH: FileHandle?
    private lazy var tts = AVSpeechSynthesizer()
    private var loadedAt = Date()
    private var loaded = false, lastIns = ""

    init(link: String) { self.link = link; super.init(nibName: nil, bundle: nil) }
    required init?(coder: NSCoder) { fatalError() }

    // MARK: - 畫面
    override func viewDidLoad() {
        super.viewDidLoad()
        view.backgroundColor = UIColor(named: "LaunchBg")
        store.pick()
        let c = WKWebViewConfiguration()
        c.setURLSchemeHandler(store, forURLScheme: WebStore.scheme)
        c.allowsInlineMediaPlayback = true
        c.mediaTypesRequiringUserActionForPlayback = []
        c.userContentController.add(Weak(self), name: "nb")
        c.userContentController.addUserScript(WKUserScript(source: shim(), injectionTime: .atDocumentStart, forMainFrameOnly: true))
        web = WKWebView(frame: view.bounds, configuration: c)
        web.autoresizingMask = [.flexibleWidth, .flexibleHeight]
        web.isOpaque = false; web.backgroundColor = .clear
        web.scrollView.contentInsetAdjustmentBehavior = .never
        web.scrollView.bounces = false; web.scrollView.showsVerticalScrollIndicator = false
        web.scrollView.pinchGestureRecognizer?.isEnabled = false
        web.allowsLinkPreview = false
        web.navigationDelegate = self; web.uiDelegate = self
        if #available(iOS 16.4, *) { web.isInspectable = true }
        view.addSubview(web)
    }
    /// 等畫面真的排好、知道瀏海多大之後才載入，不然網頁拿到的安全區域會是 0
    override func viewDidLayoutSubviews() { super.viewDidLayoutSubviews(); if !loaded, view.window != nil { loaded = true; load() }; insets() }
    override func viewSafeAreaInsetsDidChange() { super.viewSafeAreaInsetsDidChange(); insets() }
    private func insets() {
        let i = view.safeAreaInsets, k = "\(i)"; guard loaded, k != lastIns else { return }; lastIns = k; pushInsets()
    }
    private func pushInsets() {
        let i = view.safeAreaInsets
        js("(s=>{s.setProperty('--sat','\(i.top)px');s.setProperty('--sab','\(i.bottom)px');s.setProperty('--sal','\(i.left)px');s.setProperty('--sar','\(i.right)px')})(document.documentElement.style);window.dispatchEvent(new Event('resize'));window.dispatchEvent(new Event('nbinsets'))")
    }
    private func shim() -> String {
        guard let u = Bundle.main.url(forResource: "nb", withExtension: "js"), let s = try? String(contentsOf: u, encoding: .utf8) else { return "" }
        let l = link.replacingOccurrences(of: "\\", with: "").replacingOccurrences(of: "'", with: "").replacingOccurrences(of: "\n", with: "")
        return s.replacingOccurrences(of: "__LINK__", with: l).replacingOccurrences(of: "__VER__", with: store.shell).replacingOccurrences(of: "__DEV__", with: WebController.dev).replacingOccurrences(of: "__PAD__", with: UIDevice.current.userInterfaceIdiom == .pad ? "true" : "false")
    }
    private func load() { loadedAt = Date(); web.load(URLRequest(url: WebStore.home)); waitReady(0) }

    /// 等網頁準備好。下載的新版如果 30 秒還打不開，換回 App 內附的那一份
    private func waitReady(_ n: Int) {
        let at = loadedAt
        DispatchQueue.main.asyncAfter(deadline: .now() + 0.5) { [weak self] in
            guard let s = self, s.loadedAt == at else { return }
            s.web.evaluateJavaScript("window.__ready===true") { r, _ in
                if (r as? Bool) == true { s.store.ready(); s.pushInsets(); s.test() }
                else if n < 60 { s.waitReady(n + 1) }
                else if s.store.usingNew { s.store.drop(); s.load() }
            }
        }
    }
    func onLink(_ u: String) { if let j = json(u) { js("window.onLink&&onLink(\(j))") } }
    func js(_ s: String) { web.evaluateJavaScript(s, completionHandler: nil) }
    private func json(_ s: String) -> String? { (try? JSONSerialization.data(withJSONObject: [s])).flatMap { String(data: $0, encoding: .utf8) }.map { String($0.dropFirst().dropLast()) } }

    override var preferredStatusBarStyle: UIStatusBarStyle { light ? .darkContent : .lightContent }
    override var prefersStatusBarHidden: Bool { mode == 1 }
    override var prefersHomeIndicatorAutoHidden: Bool { mode == 1 }
    override var preferredScreenEdgesDeferringSystemGestures: UIRectEdge { mode == 1 ? .bottom : [] }
    override var supportedInterfaceOrientations: UIInterfaceOrientationMask {
        switch mode { case 1: return .landscape; case 2: return .portrait; default: return UIDevice.current.userInterfaceIdiom == .pad ? .all : .portrait }
    }
    private func orient(_ m: Int) {
        guard m != mode else { return }; mode = m
        setNeedsStatusBarAppearanceUpdate(); setNeedsUpdateOfHomeIndicatorAutoHidden(); setNeedsUpdateOfScreenEdgesDeferringSystemGestures()
        if #available(iOS 16.0, *) {
            setNeedsUpdateOfSupportedInterfaceOrientations()
            view.window?.windowScene?.requestGeometryUpdate(.iOS(interfaceOrientations: supportedInterfaceOrientations)) { _ in }
        } else {
            UIDevice.current.setValue((m == 1 ? UIInterfaceOrientation.landscapeRight : .portrait).rawValue, forKey: "orientation"); UIViewController.attemptRotationToDeviceOrientation()
        }
    }

    // MARK: - 網頁呼叫的功能
    func userContentController(_ u: WKUserContentController, didReceive m: WKScriptMessage) {
        guard m.frameInfo.isMainFrame, m.frameInfo.securityOrigin.protocol == WebStore.scheme, let d = m.body as? [String: Any], let f = d["f"] as? String else { return }
        let a = d["a"] as? [Any] ?? []
        func s(_ i: Int) -> String { i < a.count ? a[i] as? String ?? "" : "" }
        func n(_ i: Int) -> Double { i < a.count ? (a[i] as? NSNumber)?.doubleValue ?? 0 : 0 }
        switch f {
        case "vib": haptics.play(ms: n(0), amp: n(1))
        case "say": say(s(0), n(1), n(2), n(3))
        case "hush": tts.stopSpeaking(at: .immediate)
        case "orient": orient(Int(n(0)))
        case "keepOn": UIApplication.shared.isIdleTimerDisabled = n(0) == 1
        case "bars": light = n(1) != 0; if let c = UIColor(hex: s(0)) { view.backgroundColor = c }; setNeedsStatusBarAppearanceUpdate()
        case "open": open(s(0))
        case "copy": UIPasteboard.general.string = s(0)
        case "share": present([s(0)])
        case "line":
            let t = s(0).addingPercentEncoding(withAllowedCharacters: .alphanumerics) ?? ""
            if let u = URL(string: "line://msg/text/\(t)"), UIApplication.shared.canOpenURL(u) { UIApplication.shared.open(u) } else { present([s(0)]) }
        case "saveImg": saveImage(s(0))
        case "shareImg": if let i = image(s(0)) { present(s(2).isEmpty ? [i] : [i, s(2)]) }
        case "shareFiles": shareFiles(s(0), s(1))
        case "saveBegin": saveBegin(s(0))
        case "saveChunk": if let d = Data(base64Encoded: s(0)) { saveH?.write(d) }
        case "saveEnd": saveH?.closeFile(); saveH = nil; if let u = saveURL { saveURL = nil; export(u) }
        case "webUpd": store.update(to: s(0)) { [weak self] e in self?.js("window.Upd&&Upd.onIos(\(self?.json(e ?? "") ?? "\"\""))") }
        case "reload": store.pick(); load()
        case "look": UIApplication.shared.setAlternateIconName(n(0) > 0 ? "Icon\(Int(n(0)))" : nil)
        default: break
        }
    }
    private func say(_ t: String, _ pitch: Double, _ rate: Double, _ vol: Double) {
        guard !t.isEmpty, vol > 0 else { return }; tts.stopSpeaking(at: .immediate)
        let u = AVSpeechUtterance(string: t); u.voice = AVSpeechSynthesisVoice(language: "zh-TW")
        u.pitchMultiplier = Float(min(2, max(0.5, pitch))); u.rate = Float(min(0.65, max(0.35, 0.5 * rate))); u.volume = Float(min(1, vol)); tts.speak(u)
    }
    private func open(_ s: String) { if let u = URL(string: s), ["http", "https", "mailto", "line"].contains(u.scheme?.lowercased() ?? "") { UIApplication.shared.open(u) } }
    private func image(_ b: String) -> UIImage? { Data(base64Encoded: b).flatMap { UIImage(data: $0) } }
    private func saveImage(_ b: String) {
        guard let i = image(b) else { return }
        PHPhotoLibrary.requestAuthorization(for: .addOnly) { [weak self] st in
            guard st == .authorized || st == .limited else { DispatchQueue.main.async { self?.js("toast('沒有相簿權限，請到「設定 → 棋樂無窮」打開照片',4000)") }; return }
            PHPhotoLibrary.shared().performChanges({ PHAssetChangeRequest.creationRequestForAsset(from: i) }) { ok, _ in if !ok { DispatchQueue.main.async { self?.js("toast('圖片沒有存成功',3000)") } } }
        }
    }
    private func tmp(_ name: String) -> URL {
        let n = name.replacingOccurrences(of: "/", with: "_").replacingOccurrences(of: ":", with: "_")
        return FileManager.default.temporaryDirectory.appendingPathComponent(n.isEmpty || n.hasPrefix(".") ? "file" : n)
    }
    private func saveBegin(_ n: String) { let u = tmp(n); FileManager.default.createFile(atPath: u.path, contents: nil); saveURL = u; saveH = try? FileHandle(forWritingTo: u) }
    private func export(_ u: URL) { let p = UIDocumentPickerViewController(forExporting: [u], asCopy: true); top.present(p, animated: true) }
    private func shareFiles(_ j: String, _ t: String) {
        guard let d = j.data(using: .utf8), let L = try? JSONSerialization.jsonObject(with: d) as? [[String: Any]] else { return }
        var items: [Any] = []
        for (i, o) in L.enumerated() {
            guard let b = o["b64"] as? String, let x = Data(base64Encoded: b) else { continue }
            let m = o["mime"] as? String ?? ""
            if m.hasPrefix("image/"), let im = UIImage(data: x) { items.append(im) } else { let u = tmp((o["name"] as? String) ?? "file\(i + 1).\(m.hasSuffix("pdf") ? "pdf" : m.hasPrefix("text") ? "txt" : "dat")"); try? x.write(to: u); items.append(u) }
        }
        if !t.isEmpty { items.append(t) }; if !items.isEmpty { present(items) }
    }
    private var top: UIViewController { var v: UIViewController = self; while let p = v.presentedViewController, !p.isBeingDismissed { v = p }; return v }
    private func present(_ items: [Any]) {
        let v = UIActivityViewController(activityItems: items, applicationActivities: nil)
        if let p = v.popoverPresentationController { p.sourceView = view; p.sourceRect = CGRect(x: view.bounds.midX, y: view.bounds.maxY - 80, width: 1, height: 1) }
        top.present(v, animated: true)
    }

    // MARK: - WKWebView
    func webView(_ w: WKWebView, decidePolicyFor a: WKNavigationAction, decisionHandler h: @escaping (WKNavigationActionPolicy) -> Void) {
        guard let u = a.request.url else { return h(.cancel) }
        if u.scheme == WebStore.scheme || u.scheme == "about" || u.scheme == "blob" { return h(.allow) }
        if a.targetFrame?.isMainFrame != false { open(u.absoluteString) }; h(.cancel)
    }
    func webView(_ w: WKWebView, createWebViewWith c: WKWebViewConfiguration, for a: WKNavigationAction, windowFeatures f: WKWindowFeatures) -> WKWebView? { if let u = a.request.url { open(u.absoluteString) }; return nil }
    func webViewWebContentProcessDidTerminate(_ w: WKWebView) { load() }
    func webView(_ w: WKWebView, didFailProvisionalNavigation n: WKNavigation!, withError e: Error) { if store.usingNew { store.drop(); load() } }
    func webView(_ w: WKWebView, requestMediaCapturePermissionFor o: WKSecurityOrigin, initiatedByFrame f: WKFrameInfo, type: WKMediaCaptureType, decisionHandler h: @escaping (WKPermissionDecision) -> Void) {
        try? AVAudioSession.sharedInstance().setAllowHapticsAndSystemSoundsDuringRecording(true)   // 開麥克風時也要能震動
        h(o.protocol == WebStore.scheme && f.isMainFrame ? .grant : .deny)
    }
    func webView(_ w: WKWebView, runJavaScriptAlertPanelWithMessage m: String, initiatedByFrame f: WKFrameInfo, completionHandler h: @escaping () -> Void) {
        let a = UIAlertController(title: nil, message: m, preferredStyle: .alert); a.addAction(UIAlertAction(title: "好", style: .default) { _ in h() }); top.present(a, animated: true)
    }
    func webView(_ w: WKWebView, runJavaScriptConfirmPanelWithMessage m: String, initiatedByFrame f: WKFrameInfo, completionHandler h: @escaping (Bool) -> Void) {
        let a = UIAlertController(title: nil, message: m, preferredStyle: .alert); a.addAction(UIAlertAction(title: "取消", style: .cancel) { _ in h(false) }); a.addAction(UIAlertAction(title: "確定", style: .default) { _ in h(true) }); top.present(a, animated: true)
    }
    func webView(_ w: WKWebView, runJavaScriptTextInputPanelWithPrompt p: String, defaultText t: String?, initiatedByFrame f: WKFrameInfo, completionHandler h: @escaping (String?) -> Void) {
        h(p == "__nb__" && f.isMainFrame && t == "paste" ? UIPasteboard.general.string ?? "" : nil)
    }

    // MARK: - 雲端模擬器自動測試（只有測試時才會帶 BD_TEST，平常不會執行）
    private func test() {
        guard let b = ProcessInfo.processInfo.environment["BD_TEST"], let d = Data(base64Encoded: b), let s = String(data: d, encoding: .utf8) else { return }
        web.callAsyncJavaScript(s, arguments: [:], in: nil, in: .page) { r in
            var o = ""; switch r { case .success(let v): o = "\(v)"; case .failure(let e): o = "ERR \(e)" }
            o += "\nvib=\(self.haptics.count) size=\(self.view.bounds.size) safe=\(self.view.safeAreaInsets)"
            try? o.write(to: FileManager.default.urls(for: .documentDirectory, in: .userDomainMask)[0].appendingPathComponent("test.txt"), atomically: true, encoding: .utf8)
        }
    }
}

/// 避免網頁和畫面互相抓住不放
private final class Weak: NSObject, WKScriptMessageHandler {
    weak var t: WebController?; init(_ t: WebController) { self.t = t }
    func userContentController(_ u: WKUserContentController, didReceive m: WKScriptMessage) { t?.userContentController(u, didReceive: m) }
}
extension UIColor {
    convenience init?(hex: String) {
        var h = hex; if h.hasPrefix("#") { h.removeFirst() }; guard h.count == 6, let v = UInt32(h, radix: 16) else { return nil }
        self.init(red: CGFloat(v >> 16 & 255) / 255, green: CGFloat(v >> 8 & 255) / 255, blue: CGFloat(v & 255) / 255, alpha: 1)
    }
}
