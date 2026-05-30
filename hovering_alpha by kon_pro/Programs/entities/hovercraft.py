# ゲームエンジンのインポート
import pyxel

# ホバークラフトクラス↓
class HoverCraft():
    # ホバークラフト(以下ホバー)のタイプ
    HOVER_NONE = "none"
    HOVER_RIDDEN = "ridden"
    HOVER_SHIELD = "shield"
    
    def __init__(self, app, x, y, dir, status):
        # アプリケーション・場面読み込み＆その他定義
        self.app = app
        self.x = x
        self.y = y
        self.dir = dir
        self.status = status
        
    # ホバーの更新
    def update(self):
    
        # 移動
        if self.status == HoverCraft.HOVER_NONE:
            if self.dir:
                self.x += 2
            else:
                self.x -= 2
        elif self.status == HoverCraft.HOVER_RIDDEN:
            if self.dir:
                self.x += 1
            else:
                self.x -= 1
        elif self.status == HoverCraft.HOVER_SHIELD:
            if self.app.player.game_level == 4:
                if self.dir:
                    self.y += 2
                else:
                    self.y -= 2
            else:
                if self.dir:
                    self.y += 1
                else:
                    self.y -= 1
                
        # スクロール処理
        if self.app.scrolling and self.status != HoverCraft.HOVER_SHIELD:
            self.y += 1
        
        # 方向転換
        if self.status == HoverCraft.HOVER_RIDDEN:
            if self.app.player.dir:
                self.dir = True
            else:
                self.dir = False
        
        if self.status != HoverCraft.HOVER_SHIELD:
            if self.app.player.game_level == 4 or self.app.player.free_motion:
                self.x = self.app.player.x
                self.y = self.app.player.y + 16
                
            if self.x >= self.app.right_x - 16:
                self.dir = False
            elif self.x <= self.app.left_x:
                self.dir = True
        else:
            if self.y >= self.app.ground_y:
                self.dir = False
            elif self.y <= self.app.ceiling_y - 16:
                self.dir = True
            
        # 画面外に出たホバーを削除
        if (self.x < -16 or self.x > pyxel.width) or (self.y < -3 or self.y > pyxel.height):
            self.app.hovercrafts.remove(self)
            
    # ホバーの描画
    def draw(self):
        if self.status == HoverCraft.HOVER_NONE or self.status == HoverCraft.HOVER_RIDDEN:
            if self.app.player.game_level == 1:
                pyxel.blt(self.x, self.y, 0, 0, 40, 16, 3, pyxel.COLOR_BLACK)
            elif self.app.player.game_level == 2:
                pyxel.blt(self.x, self.y, 0, 0, 44, 16, 3, pyxel.COLOR_BLACK)
            elif self.app.player.game_level == 3:
                pyxel.blt(self.x, self.y, 0, 0, 48, 16, 3, pyxel.COLOR_BLACK)
            elif self.app.player.game_level == 4:
                pyxel.blt(self.x, self.y, 0, 0, 52, 16, 3, pyxel.COLOR_BLACK)
        elif self.status == HoverCraft.HOVER_SHIELD:
            if self.app.player.game_level == 1:
                pyxel.blt(self.x, self.y, 0, 0, 56, 3, 16, pyxel.COLOR_BLACK)
            elif self.app.player.game_level == 2:
                pyxel.blt(self.x, self.y, 0, 4, 56, 3, 16, pyxel.COLOR_BLACK)
            elif self.app.player.game_level == 3:
                pyxel.blt(self.x, self.y, 0, 8, 56, 3, 16, pyxel.COLOR_BLACK)
            elif self.app.player.game_level == 4:
                pyxel.blt(self.x, self.y, 0, 12, 56, 3, 16, pyxel.COLOR_BLACK)
        