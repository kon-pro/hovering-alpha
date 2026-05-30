# ゲームエンジンのインポート
import pyxel
# 弾丸のインポート
from entities.bullet import Bullet

# 敵クラス↓
class Enemy:
    GRAVITY = 0
    EAGLE_III = 1
    
    def __init__(self, app, scene, x, y, dir, dir_h, type, start_count, judgmented):
        # アプリケーション・場面読み込み＆その他定義
        self.app = app
        self.scene = scene
        self.x = x
        self.y = y
        self.dir = dir
        self.dir_h = dir_h
        self.type = type
        self.start_count = start_count
        self.judgmented = judgmented
        self.stage = 0
        self.count = 0
        
    # 敵の更新
    def update(self):
        
        # スクロール処理
        if self.app.scrolling:
            self.y += 1
        
        # グラビティ
        if self.type == Enemy.GRAVITY:
            # ステージ0：スポーン直後のクールタイム
            if self.stage == 0:
                self.count += 1
                if self.count >= self.start_count:
                    self.stage = 1
                    self.count = 0
            # ステージ1：横移動
            elif self.stage == 1:
                if self.x > self.app.right_x - 8:
                    self.dir = False
                elif self.x < self.app.left_x:
                    self.dir = True
                if self.dir:
                    if self.scene.hard_enemy_timer > 0:
                        self.x += 2
                    else:
                        self.x += 1
                else:
                    if self.scene.hard_enemy_timer > 0:
                        self.x -= 2
                    else:
                        self.x -= 1
                self.count += 1
                if self.count >= 45:
                    self.stage = 2
                    self.count = 0
            # ステージ2：プレイヤー追跡つき縦移動＆弾丸発射
            elif self.stage == 2:
                if self.y < self.app.player.y - 2:
                    self.dir_h = True
                elif self.y > self.app.player.y + 2:
                    self.dir_h = False
                else:
                    if self.x < self.app.player.x:
                        self.app.bullets.append(Bullet(self.app, self.scene, self.x + 8, self.y + 8, True, False, Bullet.BULLET_ENEMY))
                    else:
                        self.app.bullets.append(Bullet(self.app, self.scene, self.x + 8, self.y + 8, False, False, Bullet.BULLET_ENEMY))
                    self.stage = 3
                    self.count = 0
                if self.dir_h:
                    if self.scene.hard_enemy_timer > 0:
                        self.y += 2
                    else:
                        self.y += 1
                else:
                    if self.scene.hard_enemy_timer > 0:
                        self.y -= 2
                    else:
                        self.y -= 1
            # ステージ3：クールタイム
            elif self.stage == 3:
                self.count += 1
                if self.count >= 45:
                    self.stage = 1
                    self.count = 0
        # イーグル3世
        elif self.type == Enemy.EAGLE_III:
            self.count += 1
            if self.count >= 900:
                self.app.enemies_eagleIII.remove(self)
            
            if self.dir:
                self.x += 2
            else:
                self.x -= 2
                
            if pyxel.btnp(pyxel.KEY_D):
                    self.app.bullets.append(Bullet(self.app, self.scene, self.x + 5, self.y + 5, True, True, Bullet.BULLET_ENEMY))
                    self.app.bullets.append(Bullet(self.app, self.scene, self.x + 5, self.y + 5, False, True, Bullet.BULLET_ENEMY))
            
            if self.x < self.app.left_x:
                self.dir = True
            elif self.x > self.app.right_x:
                self.dir = False
        # 画面外に出た敵を削除
        if self.x < -20 or self.x > pyxel.width + 4 or self.y < -16 or self.y > pyxel.height + 4:
            if self.type == Enemy.GRAVITY:
                self.app.enemies_gravity.remove(self)
            elif self.type == Enemy.EAGLE_III:
                self.app.enemies_eagleIII.remove(self)
            
    # 敵の描画
    def draw(self):
        # ハードモード
        if self.scene.hard_enemy_timer > 0:
            if (pyxel.frame_count // 5) % 3 == 0:
                pyxel.blt(self.x, self.y, 0, 160, 0, 16, 16, pyxel.COLOR_BLACK)
            elif (pyxel.frame_count // 5) % 3 == 1:
                pyxel.blt(self.x, self.y, 0, 160, 16, 16, 16, pyxel.COLOR_BLACK)
            elif (pyxel.frame_count // 5) % 3 == 2:
                pyxel.blt(self.x, self.y, 0, 160, 32, 16, 16, pyxel.COLOR_BLACK)
        
        if self.type == Enemy.GRAVITY:
            if self.stage == 0:
                if (pyxel.frame_count // 5) % 2 == 0:
                    pyxel.blt(self.x, self.y, 0, 144, 48, 16, 16, pyxel.COLOR_PINK)
                elif (pyxel.frame_count // 5) % 2 == 1:
                    pyxel.blt(self.x, self.y, 0, 144, 64, 16, 16, pyxel.COLOR_PINK)
            else:
                if (pyxel.frame_count // 5) % 3 == 0:
                    pyxel.blt(self.x, self.y, 0, 144, 0, 16, 16, pyxel.COLOR_PINK)
                elif (pyxel.frame_count // 5) % 3 == 1:
                    pyxel.blt(self.x, self.y, 0, 144, 16, 16, 16, pyxel.COLOR_PINK)
                elif (pyxel.frame_count // 5) % 3 == 2:
                    pyxel.blt(self.x, self.y, 0, 144, 32, 16, 16, pyxel.COLOR_PINK)
        elif self.type == Enemy.EAGLE_III:
            if self.dir:
                if (pyxel.frame_count // 5) % 3 == 0:
                    pyxel.blt(self.x, self.y, 0, 176, 0, 16, 16, pyxel.COLOR_BLACK)
                elif (pyxel.frame_count // 5) % 3 == 1:
                    pyxel.blt(self.x, self.y, 0, 176, 16, 16, 16, pyxel.COLOR_BLACK)
                elif (pyxel.frame_count // 5) % 3 == 2:
                    pyxel.blt(self.x, self.y, 0, 176, 32, 16, 16, pyxel.COLOR_BLACK)
            else:
                if (pyxel.frame_count // 5) % 3 == 0:
                    pyxel.blt(self.x, self.y, 0, 192, 0, 16, 16, pyxel.COLOR_BLACK)
                elif (pyxel.frame_count // 5) % 3 == 1:
                    pyxel.blt(self.x, self.y, 0, 192, 16, 16, 16, pyxel.COLOR_BLACK)
                elif (pyxel.frame_count // 5) % 3 == 2:
                    pyxel.blt(self.x, self.y, 0, 192, 32, 16, 16, pyxel.COLOR_BLACK)
            