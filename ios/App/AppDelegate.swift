import UIKit

@main
final class AppDelegate: UIResponder, UIApplicationDelegate {
    func application(_ app: UIApplication, didFinishLaunchingWithOptions o: [UIApplication.LaunchOptionsKey: Any]?) -> Bool { true }
    func application(_ app: UIApplication, configurationForConnecting s: UISceneSession, options: UIScene.ConnectionOptions) -> UISceneConfiguration {
        let c = UISceneConfiguration(name: "Main", sessionRole: s.role); c.delegateClass = SceneDelegate.self; return c
    }
}

final class SceneDelegate: UIResponder, UIWindowSceneDelegate {
    var window: UIWindow?
    private var vc: WebController?

    func scene(_ scene: UIScene, willConnectTo session: UISceneSession, options: UIScene.ConnectionOptions) {
        guard let ws = scene as? UIWindowScene else { return }
        let v = WebController(link: options.urlContexts.first?.url.absoluteString ?? ""); vc = v
        let w = UIWindow(windowScene: ws); w.rootViewController = v; w.makeKeyAndVisible(); window = w
    }
    func scene(_ scene: UIScene, openURLContexts c: Set<UIOpenURLContext>) { if let u = c.first?.url { vc?.onLink(u.absoluteString) } }
    func sceneDidBecomeActive(_ scene: UIScene) { vc?.haptics.start() }
    func sceneDidEnterBackground(_ scene: UIScene) { vc?.haptics.stop() }
}
