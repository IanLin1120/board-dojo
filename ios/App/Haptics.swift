import CoreHaptics
import UIKit

/// 震動：把 Android 的「毫秒＋強度 0～255」換成 iPhone 的 Core Haptics。短的用一下清脆的敲擊，長的用持續的低頻震動。
final class Haptics {
    private let q = DispatchQueue(label: "haptics", qos: .userInteractive)
    private let hw = CHHapticEngine.capabilitiesForHardware().supportsHaptics
    private var engine: CHHapticEngine?
    private var last: CHHapticPatternPlayer?
    private(set) var count = 0
    private let old = UIImpactFeedbackGenerator(style: .medium)

    func start() { q.async { self.boot() } }
    func stop() { q.async { self.last = nil; self.engine?.stop(completionHandler: nil); self.engine = nil } }

    private func boot() {
        guard hw, engine == nil else { return }
        do {
            let e = try CHHapticEngine()
            e.playsHapticsOnly = true
            e.stoppedHandler = { [weak self] _ in self?.q.async { self?.engine = nil; self?.last = nil } }
            e.resetHandler = { [weak self] in self?.q.async { do { try self?.engine?.start() } catch { self?.engine = nil } } }
            try e.start(); engine = e
        } catch { engine = nil }
    }

    func play(ms: Double, amp: Double) {
        count += 1
        guard hw else { DispatchQueue.main.async { self.old.impactOccurred(intensity: CGFloat(amp > 0 ? min(1, max(0.3, amp / 255)) : 0.7)) }; return }
        q.async {
            self.boot(); guard let e = self.engine else { return }
            let d = min(1.2, max(0.01, ms / 1000)), a = amp > 0 ? min(1, amp / 255) : 0.55
            let i = Float(min(1, 0.22 + 0.78 * pow(a, 0.75)))
            var ev: [CHHapticEvent] = []
            if d <= 0.035 {
                ev.append(CHHapticEvent(eventType: .hapticTransient, parameters: [.init(parameterID: .hapticIntensity, value: i), .init(parameterID: .hapticSharpness, value: 0.55)], relativeTime: 0))
            } else {
                if a > 0.5 { ev.append(CHHapticEvent(eventType: .hapticTransient, parameters: [.init(parameterID: .hapticIntensity, value: i), .init(parameterID: .hapticSharpness, value: 0.4)], relativeTime: 0)) }
                ev.append(CHHapticEvent(eventType: .hapticContinuous, parameters: [.init(parameterID: .hapticIntensity, value: i), .init(parameterID: .hapticSharpness, value: d > 0.12 ? 0.18 : 0.35)], relativeTime: 0, duration: d))
            }
            do {
                let p = try e.makePlayer(with: try CHHapticPattern(events: ev, parameters: []))
                if d > 0.035 { try? self.last?.stop(atTime: CHHapticTimeImmediate); self.last = p }   // 新的長震動蓋掉舊的，和 Android 一樣
                try p.start(atTime: CHHapticTimeImmediate)
            } catch { self.engine = nil }
        }
    }
}
