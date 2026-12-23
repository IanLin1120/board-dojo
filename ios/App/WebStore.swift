import Foundation
import WebKit

/// 網頁檔案從哪裡來：App 內附的一份，或之後下載的新版。每次開啟都用版本比較新的那一份；新版打不開就自動換回內附的。
final class WebStore: NSObject, WKURLSchemeHandler {
    static let scheme = "bd", home = URL(string: "bd://localhost/index.html")!
    static let source = "https://ianlin1120.github.io/board-dojo/index.html"
    private let ud = UserDefaults.standard
    private var stopped = Set<ObjectIdentifier>()
    private let dir: URL = {
        let d = FileManager.default.urls(for: .applicationSupportDirectory, in: .userDomainMask)[0].appendingPathComponent("web", isDirectory: true)
        try? FileManager.default.createDirectory(at: d, withIntermediateDirectories: true); return d
    }()
    private var bundled: URL { Bundle.main.resourceURL!.appendingPathComponent("web", isDirectory: true) }
    var shell: String { Bundle.main.infoDictionary?["CFBundleShortVersionString"] as? String ?? "" }
    private(set) var usingNew = false

    static func newer(_ a: String, _ b: String) -> Bool { a.compare(b, options: .numeric) == .orderedDescending }

    func pick() {
        let v = ud.string(forKey: "webVer") ?? ""
        usingNew = !v.isEmpty && WebStore.newer(v, shell) && ud.integer(forKey: "webBad") < 2 && FileManager.default.fileExists(atPath: dir.appendingPathComponent("index.html").path)
        if usingNew { ud.set(ud.integer(forKey: "webBad") + 1, forKey: "webBad") }   // 成功打開後才歸零，連續兩次打不開就不用新版
    }
    func ready() { ud.set(0, forKey: "webBad") }
    func drop() { ud.removeObject(forKey: "webVer"); usingNew = false }

    func webView(_ w: WKWebView, start t: WKURLSchemeTask) {
        guard let u = t.request.url else { return }
        var n = u.path; while n.hasPrefix("/") { n.removeFirst() }; if n.isEmpty { n = "index.html" }
        let f = (n == "index.html" && usingNew ? dir : bundled).appendingPathComponent(n)
        guard !n.contains(".."), let d = try? Data(contentsOf: f) else {
            t.didReceive(HTTPURLResponse(url: u, statusCode: 404, httpVersion: "HTTP/1.1", headerFields: ["Content-Length": "0"])!); t.didFinish(); return
        }
        let ext = (n as NSString).pathExtension.lowercased()
        let mime = ["html": "text/html; charset=utf-8", "js": "text/javascript; charset=utf-8", "png": "image/png", "webmanifest": "application/manifest+json"][ext] ?? "application/octet-stream"
        t.didReceive(HTTPURLResponse(url: u, statusCode: 200, httpVersion: "HTTP/1.1", headerFields: ["Content-Type": mime, "Content-Length": "\(d.count)", "Cache-Control": "no-store"])!)
        t.didReceive(d); t.didFinish()
    }
    func webView(_ w: WKWebView, stop t: WKURLSchemeTask) {}

    /// 下載新版介面。只從自己的 GitHub Pages 下載，內容要完整、版本號要對得上才會換
    func update(to v: String, done: @escaping (String?) -> Void) {
        guard v.range(of: #"^\d+(\.\d+){1,3}$"#, options: .regularExpression) != nil, var c = URLComponents(string: WebStore.source) else { return done("版本號不正確") }
        c.queryItems = [URLQueryItem(name: "v", value: v)]
        var r = URLRequest(url: c.url!, cachePolicy: .reloadIgnoringLocalCacheData, timeoutInterval: 90); r.setValue("gzip", forHTTPHeaderField: "Accept-Encoding")
        URLSession.shared.dataTask(with: r) { d, res, e in
            var err: String?
            if e != nil { err = "網路連線失敗" }
            else if (res as? HTTPURLResponse)?.statusCode != 200 || (res as? HTTPURLResponse)?.url?.host != "ianlin1120.github.io" { err = "下載失敗" }
            else if let d = d, d.count > 3_000_000, let s = String(data: d, encoding: .utf8), s.contains("const APP_VERSION = '\(v)'"), s.hasSuffix("</html>\n") || s.hasSuffix("</html>") {
                do { try d.write(to: self.dir.appendingPathComponent("index.html"), options: .atomic); self.ud.set(v, forKey: "webVer"); self.ud.set(0, forKey: "webBad") } catch { err = "空間不足，存不進去" }
            } else { err = "下載的內容不完整，請稍後再試" }
            DispatchQueue.main.async { done(err) }
        }.resume()
    }
}
