# ゲームエンジンのインポート
import pyxel
# エンティティのインポート
from entities import Player, Effect

class TutorialScene():
    def __init__(self, app):
        # アプリケーションの読み込み処理
        self.app = app
        
    def reset(self):
        # 音楽の再生
        pyxel.stop()
        pyxel.playm(2, loop=True)
        # ボタンの定義
        self.app.button = 0
        
    # タイトル画面の更新
    def update(self):
            
        # ボタン決定処理
        if pyxel.btnr(pyxel.KEY_D):
            # タイトル画面へ切り替え
            self.app.scene_toggle("start")
    
    # チュートリアル画面の描画
    def draw(self):
        # プレイヤーの操作説明
        if self.app.button == 0:
            for i in range(0, 6):
                pyxel.rect(5 + 35 * i, 5, 30, pyxel.height - 10, pyxel.COLOR_CYAN)
            # ジャンプアニメーション
            if (pyxel.frame_count // 10) % 4 == 0:
                pyxel.blt(12, 70, 0, Player.player_img_bank[0][self.app.character], Player.player_img_bank[2][(pyxel.frame_count // 5) % 3], 16, 16, pyxel.COLOR_BLACK)
            if (pyxel.frame_count // 10) % 4 == 1:
                pyxel.blt(12, 55, 0, Player.player_img_bank[0][self.app.character], Player.player_img_bank[2][(pyxel.frame_count // 5) % 3], 16, 16, pyxel.COLOR_BLACK)
            if (pyxel.frame_count // 10) % 4 == 2:
                pyxel.blt(12, 40, 0, Player.player_img_bank[0][self.app.character], Player.player_img_bank[2][(pyxel.frame_count // 5) % 3], 16, 16, pyxel.COLOR_BLACK)
            if (pyxel.frame_count // 10) % 4 == 3:
                pyxel.blt(12, 55, 0, Player.player_img_bank[0][self.app.character], Player.player_img_bank[2][(pyxel.frame_count // 5) % 3], 16, 16, pyxel.COLOR_BLACK)
            pyxel.text(9, pyxel.height - 25, "W=JUMP", pyxel.COLOR_YELLOW)
            
            # ホバリング(空中停止)アニメーション
            if (pyxel.frame_count // 10) % 4 == 0:
                pyxel.blt(47, 70, 0, Player.player_img_bank[0][self.app.character], Player.player_img_bank[2][(pyxel.frame_count // 5) % 3], 16, 16, pyxel.COLOR_BLACK)
            if (pyxel.frame_count // 10) % 4 == 1:
                pyxel.blt(47, 40, 0, Player.player_img_bank[0][self.app.character], Player.player_img_bank[2][(pyxel.frame_count // 5) % 3], 16, 16, pyxel.COLOR_BLACK)
                pyxel.line(47, 58, 57, 58, pyxel.COLOR_LIME)
            if (pyxel.frame_count // 10) % 4 == 2:
                pyxel.blt(47, 40, 0, Player.player_img_bank[0][self.app.character], Player.player_img_bank[2][(pyxel.frame_count // 5) % 3], 16, 16, pyxel.COLOR_BLACK)
                pyxel.line(47, 58, 50, 58, pyxel.COLOR_LIME)
            if (pyxel.frame_count // 10) % 4 == 3:
                pyxel.blt(47, 55, 0, Player.player_img_bank[0][self.app.character], Player.player_img_bank[2][(pyxel.frame_count // 5) % 3], 16, 16, pyxel.COLOR_BLACK)
            pyxel.text(42, pyxel.height - 35, "S=HOVER", pyxel.COLOR_YELLOW)
                
            # 弾丸発射アニメーション
            pyxel.blt(81, 70, 0, Player.player_img_bank[0][self.app.character], Player.player_img_bank[2][(pyxel.frame_count // 5) % 3], 16, 16, pyxel.COLOR_BLACK)
            pyxel.blt(85 + ((pyxel.frame_count // 10) % 4) * 7, 77, 0, 8, 0, 8, 3, pyxel.COLOR_BLACK)
            pyxel.text(75, pyxel.height - 25, "D=BULLET", pyxel.COLOR_YELLOW)
            
            # レベルアップアニメーション
            pyxel.blt(117, 70, 0, Player.player_img_bank[0][self.app.character], Player.player_img_bank[2][(pyxel.frame_count // 5) % 3], 16, 16, pyxel.COLOR_BLACK)
            pyxel.blt(117, 50, 1, 0, 72, 16, 16, pyxel.COLOR_BLACK)
            if (pyxel.frame_count // 10) % 4 >= 1:
                pyxel.blt(117 + 5, 50 + 5, 1, 16, 72, 16, 16, pyxel.COLOR_BLACK)
            if (pyxel.frame_count // 10) % 4 >= 2:
                pyxel.blt(117 + 1, 50 + 9, 1, 16, 72, 16, 16, pyxel.COLOR_BLACK)
                pyxel.blt(117 + 9, 50 + 1, 1, 16, 72, 16, 16, pyxel.COLOR_BLACK)
            pyxel.text(108, pyxel.height - 35, "E=LEVELUP", pyxel.COLOR_YELLOW)
            
            # トリックアニメーション
            pyxel.blt(152, 70, 0, Player.player_img_bank[0][self.app.character], Player.player_img_bank[2][(pyxel.frame_count // 5) % 3], 16, 16, pyxel.COLOR_BLACK)
            if (pyxel.frame_count // 10) % 4 == 1:
                self.app.effects.append(Effect(self.app, self, 152, 50, Effect.PLAYER_TRICKING, 0, 0, False))
            pyxel.text(146, pyxel.height - 25, "K=TRICK", pyxel.COLOR_YELLOW)
            
            # ゲームオーバーアニメーション
            if (pyxel.frame_count // 10) % 4 != 3:
                pyxel.blt(187, 70, 0, Player.player_img_bank[0][self.app.character], Player.player_img_bank[2][3], 16, 16, pyxel.COLOR_PINK)
            pyxel.text(165, pyxel.height - 35, "SPACE=GAMEOVER", pyxel.COLOR_YELLOW)
            pyxel.text(10, 10, "操作説明/OPERATION", pyxel.COLOR_YELLOW, self.app.jp_font)
            
        pyxel.blt(pyxel.width - 25, pyxel.height // 2 - 16, 1, 0, 16, 20, 32, pyxel.COLOR_BLACK)
        if pyxel.btn(pyxel.KEY_W):
            pyxel.blt(pyxel.width - 25, pyxel.height // 2 - 16, 1, 0, 48, 8, 8, pyxel.COLOR_BLACK)
        if pyxel.btn(pyxel.KEY_S):
            pyxel.blt(pyxel.width - 25, pyxel.height // 2 - 16 + 24, 1, 0, 56, 8, 8, pyxel.COLOR_BLACK)