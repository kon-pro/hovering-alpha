# ゲームエンジンのインポート
import pyxel

# 流石(りゅうせき/さすが)クラス↓
class Rock:
    # 流石の種類
    QUESTION = "question"
    BLACKBALL = "black_hall"
    COIN = "coin"
    HYPER_BOOSTED = "hyper_boosted"
    
    def __init__(self, app, x, y, dir, dir_h, type):
        # アプリケーション・場面読み込み＆その他定義
        self.app = app
        self.x = x
        self.y = y
        self.dir = dir
        self.dir_h = dir_h
        self.type = type
        
    # 流石の更新
    def update(self):
        
        # 種類の更新
        if self.app.left_x <= self.x <= self.app.right_x and self.type == Rock.QUESTION:
            self.i = pyxel.rndi(0, 99)
            if self.i < 2:
                self.type = Rock.HYPER_BOOSTED
            elif self.i < 9:
                self.type = Rock.BLACKBALL
            else:
                self.type = Rock.COIN

        # 移動処理
        if self.dir:
            self.x += 2
        else:
            self.x -= 2
        
        if self.type == Rock.HYPER_BOOSTED:
            if self.dir_h:
                self.y += 3
            else:
                self.y -= 3
        else:
            if self.dir_h:
                self.y += 2
            else:
                self.y -= 2
        
        if self.y <= 0:
            self.dir_h = True
        elif self.y >= pyxel.height - 8:
            self.dir_h = False
            
        if pyxel.rndi(0, 9) == 0:
            if self.dir_h:
                self.dir_h = False
            else:
                self.dir_h = True
        
        # スクロール処理
        if self.app.scrolling:
            self.y += 1
        
        # 画面外の流石を削除
        if self.x <= -10 or self.x >= pyxel.width + 2:
            self.app.rocks.remove(self)
    
    # 流石の描画
    def draw(self):
        if self.type == Rock.QUESTION:
            pyxel.blt(self.x, self.y, 0, 0, 16, 8, 8, pyxel.COLOR_BLACK)
        elif self.type == Rock.BLACKBALL:
            pyxel.blt(self.x, self.y, 0, 8, 16, 8, 8, pyxel.COLOR_PINK)
        elif self.type == Rock.COIN:
            pyxel.blt(self.x, self.y, 0, 0, 24, 8, 8, pyxel.COLOR_BLACK)
        elif self.type == Rock.HYPER_BOOSTED:
            pyxel.blt(self.x, self.y, 0, 8, 24, 8, 8, pyxel.COLOR_BLACK)
            
        