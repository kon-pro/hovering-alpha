# ゲームエンジンのインポート
import pyxel

# 弾丸クラス↓
class Bullet:
    # 弾丸のタイプ
    BULLET_PLAYER  ="player"
    BULLET_PLAYER_HYPER = "player_hyper"
    BULLET_ENEMY = ["gravity", "eagle III"]
    
    def __init__(self, app, scene, x, y, dir, horizontal, type):
        # アプリケーション・場面読み込み＆その他定義
        self.app = app
        self.scene = scene
        self.x = x
        self.y = y
        self.dir = dir
        self.horizontal = horizontal
        self.type = type
        
    # 弾丸の更新
    def update(self):
        
        # 移動
        if self.horizontal:
            if self.type == Bullet.BULLET_PLAYER_HYPER or (self.scene.hard_enemy_timer > 0 and self.type == Bullet.BULLET_ENEMY):
                if self.dir:
                    self.y += 4
                else:
                    self.y -= 4
            else:
                if self.dir:
                    self.y += 3
                else:
                    self.y -= 3
        else:
            if self.type == Bullet.BULLET_PLAYER_HYPER or (self.scene.hard_enemy_timer > 0 and self.type == Bullet.BULLET_ENEMY):
                if self.dir:
                    self.x += 5
                else:
                    self.x -= 5
            else:
                if self.dir:
                    self.x += 3
                else:
                    self.x -= 3
        
        # スクロール処理
        if self.app.scrolling and self.type != Bullet.BULLET_ENEMY:
            self.y += 1
        
        # 画面外の弾丸を削除
        if (self.x < -8 or self.x > pyxel.width) or (self.y < -8 or self.y > pyxel.height):
            self.app.bullets.remove(self)
        
        # 弾丸タイプ切り替え(無敵状態)
        if self.type == Bullet.BULLET_PLAYER or self.type == Bullet.BULLET_PLAYER_HYPER:
            if self.app.player.game_level == 4:
                self.type = Bullet.BULLET_PLAYER_HYPER
            else:
                self.type = Bullet.BULLET_PLAYER
            
    # 弾丸の描画
    def draw(self):
        if self.horizontal:
            if self.type == Bullet.BULLET_PLAYER:
                pyxel.blt(self.x, self.y, 0, 0, 32, 3, 8, pyxel.COLOR_BLACK)
            elif self.type == Bullet.BULLET_PLAYER_HYPER:
                pyxel.blt(self.x, self.y, 0, 4, 32, 3, 8, pyxel.COLOR_PINK)
            elif self.type == Bullet.BULLET_ENEMY:
                pyxel.blt(self.x, self.y, 0, 8, 32, 3, 8, pyxel.COLOR_PINK)
        else:
            if self.type == Bullet.BULLET_PLAYER:
                pyxel.blt(self.x, self.y, 0, 8, 0, 8, 3, pyxel.COLOR_BLACK)
            elif self.type == Bullet.BULLET_PLAYER_HYPER:
                pyxel.blt(self.x, self.y, 0, 8, 4, 8, 3, pyxel.COLOR_PINK)
            elif self.type == Bullet.BULLET_ENEMY:
                pyxel.blt(self.x, self.y, 0, 8, 8, 8, 3, pyxel.COLOR_PINK)