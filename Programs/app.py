# ゲームエンジンのインポート
import pyxel
# 各シーンのインポート
from scenes import StartScene, TutorialScene, CharacterScene, GameScene, GameoverScene, GameclearScene

# アプリケーションクラス↓
class App:
    
    # 全てはここから始まる(創世)
    def __init__(self):
        # ゲームの定義
        pyxel.init(240, 135, title="hovering alpha Pyxel Edition")
        pyxel.load("assets/hovering_alpha.pyxres")
        self.jp_font = pyxel.Font("assets/umplus_j10r.bdf")
        
        # 画面のアクティブ領域の設定
        self.ceiling_y = 20
        self.ground_y = 135 - 20
        self.left_x = 20
        self.right_x = 240 - 20
        
        # スクロール処理
        self.scrolling = False
        
        # キャラクターの定義/ここではフローティ
        self.character = 0
        # ボタンの定義
        self.button = 0
        
        # 動作の是非の定義
        self.inMotion = False
        
        # デバッグモードの定義(開発用)
        self.debug_mode = False
        
        # プレイヤーの定義
        self.player = None
        # ホバークラフトの定義/格納
        self.hovercrafts = []
        # 流石(ながれいし/さすが)の定義/格納
        self.rocks = []
        # 弾丸の定義/格納
        self.bullets = []
        # 敵/グラビティの定義/格納
        self.enemies_gravity = []
        # 敵/イーグル3世の定義/格納
        self.enemies_eagleIII = []
        # エフェクトの定義/格納
        self.effects = []
        
        # 各シーンの定義
        self.scenes = {
            # タイトル画面
            "start":StartScene(self),
            # チュートリアル(操作/敵の説明用)画面
            "tutorial":TutorialScene(self),
            # キャラクター選択画面
            "character":CharacterScene(self),
            # ゲームのプレイ画面
            "game":GameScene(self),
            # ゲームオーバー画面
            "game_over":GameoverScene(self),
            # ゲームクリア画面
            "game_clear":GameclearScene(self)
        }
        # タイトル画面を設定
        self.scene_toggle("start")
        
        # 実行
        # ///
        pyxel.run(self.update, self.draw)
        # ///
    
    # 各シーンの切り替え
    def scene_toggle(self, current_scene):
        self.current_scene = current_scene
        self.scenes[self.current_scene].reset()
    
    # タイマーのカウント処理
    def timer_count(self, timer, calc):
        if calc:
            # カウントアップ
            return timer + 1
        elif timer > 0:
            # カウントダウン
            return max(timer - 1, 0)
    
    # ゲームの更新
    def update(self):
        # エフェクトのみ各シーン処理から独立して実行
        for effect in self.effects:
            effect.update()
        # 各シーンの更新
        self.scenes[self.current_scene].update()
        
    # ゲームの描画
    def draw(self):
        
        # 背景は青
        pyxel.cls(pyxel.COLOR_DARK_BLUE)
        
        # エフェクト描画(裏側)
        for effect in self.effects:
            if effect.behind:
                effect.draw()
        # 各シーンの描画
        self.scenes[self.current_scene].draw()
        # エフェクト描画(表側)
        for effect in self.effects:
            if effect.behind == False:
                effect.draw()
        
        # デバッグモードの表示(開発用)
        if self.debug_mode:
            pyxel.text(pyxel.width - 60, 5, "- DEBUG MODE -", pyxel.COLOR_RED)