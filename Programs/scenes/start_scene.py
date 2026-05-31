# ゲームエンジンのインポート
import pyxel
# プレイヤークラスのインポート
from entities import Player, Effect

# タイトル画面処理用クラス↓
class StartScene:
    
    # タイトル画面でのプレイヤーのアニメーション位置の定義
    start_animation_x = [240 // 5 - 16, 240 * 4 // 5]
    start_animation_y = [135 // 5 - 8, 135 * 4 // 5 - 8]
    
    def __init__(self, app):
        # アプリケーションの読み込み処理
        self.app = app
    
    # シーン切替時のリセット処理
    def reset(self):
        # 音楽の再生
        pyxel.stop()
        pyxel.playm(0, loop=True)
        # プレイヤー削除処理
        self.app.player = None
        # ボタンの定義
        self.app.button = 0
        # 動作停止
        self.app.inMotion = False
        # デバッグモードの無効化
        self.app.debug_mode = False
        # モブの全削除処理
        self.mob_reset()
        
    # モブ全削除処理
    def mob_reset(self):
        self.app.hovercrafts = []
        self.app.rocks = []
        self.app.bullets = []
        self.app.enemies_gravity = []
        self.app.enemies_eagleIII = []
        self.app.effects = []
        
    # タイトル画面の更新
    def update(self):
        
        # エフェクトの発生
        if pyxel.frame_count % 60 == 0:
            self.i = pyxel.rndi(0, 2)
            if self.i == 0:
                self.app.effects.append(Effect(self.app, self, -16, pyxel.rndi(0, pyxel.height - 40), Effect.CLOUD, pyxel.rndi(0, 5), self.i, True))
            if self.i == 1:
                self.app.effects.append(Effect(self.app, self, pyxel.width, pyxel.rndi(0, pyxel.height - 40), Effect.CLOUD, pyxel.rndi(0, 5), self.i, True))
            if self.i == 2:
                self.app.effects.append(Effect(self.app, self, pyxel.rndi(0, pyxel.width - 16), pyxel.height + 4, Effect.CLOUD, pyxel.rndi(0, 5), self.i, True))
        
        # ボタン選択処理
        if pyxel.btnp(pyxel.KEY_S):
            self.app.button = min(self.app.button + 1, 2)
        elif pyxel.btnp(pyxel.KEY_W):
            self.app.button = max(self.app.button - 1, 0)
            
        # デバッグモード切替(開発用)
        if pyxel.btn(pyxel.KEY_I) and pyxel.btnp(pyxel.KEY_O):
            if self.app.debug_mode:
                self.app.debug_mode = False
            else:
                self.app.debug_mode = True
                
        # ボタン決定処理
        if pyxel.btnr(pyxel.KEY_D):
            self.mob_reset()
            if self.app.button == 0:
                # ゲーム画面切り替え
                self.app.scene_toggle("game")
            elif self.app.button == 1:
                # チュートリアル画面切り替え
                self.app.scene_toggle("tutorial")
            elif self.app.button == 2:
                # キャラクター選択画面切り替え
                self.app.scene_toggle("character")
                
    # タイトル画面の描画
    def draw(self):
        # タイトル
        pyxel.text(1, 0, "ver.alpha", pyxel.COLOR_BLACK)
        pyxel.blt(pyxel.width // 2 - 36, 36, 1, 16, 0, 72, 24, pyxel.COLOR_BLACK)
        
        # 雲の描画
        for i in range(0, pyxel.width // 16):
            pyxel.blt(i * 16, pyxel.height - 16, 0, 0, 128, 16, 16, pyxel.COLOR_BLACK)
        
        # ボタン選択の描画
        pyxel.rect(pyxel.width / 2 - 50, pyxel.height / 2 + 10 + 15 * self.app.button, 100, 10, pyxel.COLOR_LIME)
        # メニューの表示
        pyxel.text(pyxel.width / 2 - 20, pyxel.height / 2 + 10 + 2, "GAME START", pyxel.COLOR_BLACK)
        pyxel.text(pyxel.width / 2 - 16, pyxel.height / 2 + 10 + 17, "TUTORIAL", pyxel.COLOR_BLACK)
        pyxel.text(pyxel.width / 2 - 18, pyxel.height / 2 + 10 + 32, "CHARACTER", pyxel.COLOR_BLACK)
        
        # タイトル画面のプレイヤーの描画(4隅)
        for i in range(2):
            for j in range(2):
                    pyxel.blt(StartScene.start_animation_x[i], StartScene.start_animation_y[j], 0, Player.player_img_bank[0][self.app.character], Player.player_img_bank[2][(pyxel.frame_count // 5) % 3], 16, 16, pyxel.COLOR_BLACK)
        
        # 操作説明の表示
        pyxel.blt(5, pyxel.height - 40, 1, 0, 16, 20, 32, pyxel.COLOR_BLACK)
        if pyxel.btn(pyxel.KEY_W):
            pyxel.blt(5, pyxel.height - 40, 1, 0, 48, 8, 8, pyxel.COLOR_BLACK)
        if pyxel.btn(pyxel.KEY_S):
            pyxel.blt(5, pyxel.height - 40 + 24, 1, 0, 56, 8, 8, pyxel.COLOR_BLACK)