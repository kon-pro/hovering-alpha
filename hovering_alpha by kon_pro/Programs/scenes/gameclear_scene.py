# ゲームエンジンのインポート
import pyxel

# ゲームクリア画面用クラス↓
class GameclearScene:
    def __init__(self, app):
        # アプリケーションの読み込み処理
        self.app = app
        
    # シーン切替時のリセット処理
    def reset(self):
        pyxel.stop()
        pyxel.playm(5, loop=False)
        self.app.scrolling = False
        self.app.inMotion = False
        self.clear_curtain = 0
    
    
    # ゲームクリア画面の更新
    def update(self):
        self.clear_curtain = min(self.clear_curtain + 1, 20)
        if pyxel.btnp(pyxel.KEY_SPACE):
            self.app.scene_toggle("start")
        
    # ゲームクリア画面の描画
    def draw(self):
        pyxel.dither(self.clear_curtain / 20)
        pyxel.rect(0, 0, pyxel.width, pyxel.height, pyxel.COLOR_LIGHT_BLUE)
        pyxel.circ(self.app.player.x + 7, self.app.player.y + 7, 10, pyxel.COLOR_DARK_BLUE)
        pyxel.circ(self.app.player.x + 8, self.app.player.y + 7, 10, pyxel.COLOR_DARK_BLUE)
        pyxel.circ(self.app.player.x + 7, self.app.player.y + 8, 10, pyxel.COLOR_DARK_BLUE)
        pyxel.circ(self.app.player.x + 8, self.app.player.y + 8, 10, pyxel.COLOR_DARK_BLUE)
        pyxel.dither(1)
        
        for i in range(0, pyxel.width // 16):
            pyxel.blt(i * 16, pyxel.height - 16, 0, 0, 128, 16, 16, pyxel.COLOR_BLACK)
        
        self.app.player.draw()
        
        pyxel.text(pyxel.width // 2 - 20, 45, "GAME CLEAR!", pyxel.COLOR_RED)
        pyxel.text(pyxel.width // 2 - 31, 61, f"FINAL COIN:{self.app.player.coin:4}", pyxel.COLOR_BLACK)
        pyxel.text(pyxel.width // 2 - 32, 61, f"FINAL COIN:{self.app.player.coin:4}", pyxel.COLOR_RED)
        pyxel.text(pyxel.width // 2 - 23, 69, f"ALL COIN:{self.app.player.hole_coin:4}", pyxel.COLOR_BLACK)
        pyxel.text(pyxel.width // 2 - 24, 69, f"ALL COIN:{self.app.player.hole_coin:4}", pyxel.COLOR_RED)
        pyxel.text(pyxel.width // 2 - 38, pyxel.height - 20, "PRESS SPACE TO EXIT", pyxel.COLOR_RED)
        
        