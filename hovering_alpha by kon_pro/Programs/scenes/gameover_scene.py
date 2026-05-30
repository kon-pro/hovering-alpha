# ゲームエンジンのインポート
import pyxel
# エンティティのインポート
from entities import Player

# ゲームオーバー画面用クラス↓
class GameoverScene():
    def __init__(self, app):
        # アプリケーションの読み込み処理
        self.app = app
        
    # シーン切替時のリセット処理
    def reset(self):
        pyxel.stop()
        pyxel.playm(4, loop=False)
        self.app.scrolling = False
        self.app.inMotion = False
        self.gameover_curtain = 0
        # self.gameover_timer = 0
    
    # ゲームオーバー画面の更新
    def update(self):
        self.gameover_curtain = min(self.gameover_curtain + 1, 10)
        if pyxel.btnp(pyxel.KEY_SPACE):
            self.app.player = None
            self.app.scene_toggle("start")
        
    # ゲームオーバー画面の描画
    def draw(self):
        
        for i in range(0, pyxel.width // 16):
            pyxel.blt(i * 16, pyxel.height - 16, 0, 0, 128, 16, 16, pyxel.COLOR_BLACK)
            
        if self.gameover_curtain > 0:
            pyxel.dither(self.gameover_curtain / 10)
            pyxel.rect(0, 0, pyxel.width, pyxel.height, pyxel.COLOR_PURPLE)
            pyxel.dither(1)
            
        pyxel.blt(pyxel.width // 2 - 8, 20, 0, Player.player_img_bank[0][self.app.character], Player.player_img_bank[2][3], 16, 16, pyxel.COLOR_PINK)
        pyxel.text(pyxel.width // 2 - 16, 45, "GAME OVER!", pyxel.COLOR_RED)
        pyxel.text(pyxel.width // 2 - 31, 61, f"FINAL COIN:{self.app.player.coin:4}", pyxel.COLOR_BLACK)
        pyxel.text(pyxel.width // 2 - 32, 61, f"FINAL COIN:{self.app.player.coin:4}", pyxel.COLOR_YELLOW)
        pyxel.text(pyxel.width // 2 - 23, 69, f"ALL COIN:{self.app.player.hole_coin:4}", pyxel.COLOR_BLACK)
        pyxel.text(pyxel.width // 2 - 24, 69, f"ALL COIN:{self.app.player.hole_coin:4}", pyxel.COLOR_YELLOW)
        pyxel.text(pyxel.width // 2 - 38, pyxel.height - 20, "PRESS SPACE TO EXIT", pyxel.COLOR_RED)