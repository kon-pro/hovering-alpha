# ゲームエンジンのインポート
import pyxel
# エンティティのインポート
from entities import Player, HoverCraft, Rock, Bullet, Effect

# 衝突判定クラス↓
class Collision:
    
    def __init__(self, app, scene):
        # アプリケーション、シーン処理の読み込み
        self.app = app
        self.scene = scene
    
    # 衝突判定
    def collision_check(self, e1x, e1y, e1w, e1h, e2x, e2y, e2w, e2h):
        if (((e1x <= e2x and abs(e1x - e2x) <= e1w) or
             (e1x > e2x and abs(e1x - e2x) <= e2w)) and
            ((e1y <= e2y and abs(e1y - e2y) <= e1h) or
             (e1y > e2y and abs(e1y - e2y) <= e2h))):
            return True
        else:
            return False
        
    # 衝突判定の更新
    def update(self):
        # # プレイヤー視点
        # HoverCraft
        for hover in self.app.hovercrafts:
            if self.collision_check(self.app.player.x, self.app.player.y, 16, 16, hover.x, hover.y, 16, 3) and hover.status != HoverCraft.HOVER_SHIELD:
                hover.status = HoverCraft.HOVER_RIDDEN
                if self.app.player.game_level == 4:
                    hover.x = self.app.player.x
                    hover.y = self.app.player.y + 16
                else:
                    self.app.player.landing = True
                    self.app.player.x = hover.x
                    self.app.player.y = hover.y - 16
        
        # Rock
        if self.scene.judgment is None:
            for rock in self.app.rocks:
                if self.collision_check(self.app.player.x, self.app.player.y, 15, 15, rock.x, rock.y, 7, 7):
                    if rock.type == Rock.COIN and self.app.player.game_level != 4:
                        self.app.player.coin += 1
                        self.app.player.hole_coin += 1
                        pyxel.play(2, 22, loop=False)
                        self.app.rocks.remove(rock)
                        self.app.effects.append(Effect(self.app, self.scene, self.app.player.x + 4, self.app.player.y - 8, Effect.COIN, 1, 0, False))
                    elif rock.type == Rock.BLACKBALL and self.scene.hard_enemy_timer <= 0 and self.app.player.cooltime_timer <= 0:
                        self.scene.hard_enemy_timer = 300
                        self.app.rocks.remove(rock)
                        pyxel.play(2, 23, loop=False)
                    elif rock.type == Rock.HYPER_BOOSTED:
                        self.app.player.game_level = 4
                        self.app.player.hyper_count = 210
                        self.app.effects.append(Effect(self.app, self.scene, self.app.player.x, self.app.player.y, Effect.PLAYER_LEVELUP, 0, 0, False))
                        self.app.rocks.remove(rock)
                        pyxel.play(2, 25, loop=False)
        
        # (プレイヤー視点)ダメージを受けていない/ジャッジメント中でないとき
        if self.app.player.cooltime_timer <= 0 and self.scene.judgment is None:
            # Bullet
            for bullet in self.app.bullets:
                if bullet.type == Bullet.BULLET_ENEMY and self.app.player.game_level != 4:
                    if bullet.horizontal and self.collision_check(self.app.player.x + 1, self.app.player.y + 1, 14, 14, bullet.x, bullet.y, 3, 8):
                        self.app.effects.append(Effect(self.app, self.scene, self.app.player.x + 4, self.app.player.y - 8, Effect.COIN, -1 * self.app.player.coin, 0, False))
                        self.app.player.player_damaged(Player.DAMAGE_SEVERE)
                        pyxel.play(2, 23, loop=False)
                    elif self.collision_check(self.app.player.x + 1, self.app.player.y + 1, 14, 14, bullet.x, bullet.y, 8, 3):
                        self.app.effects.append(Effect(self.app, self.scene, self.app.player.x + 4, self.app.player.y - 8, Effect.COIN, -5, 0, False))
                        self.app.player.player_damaged(Player.DAMAGE_COIN5)
                        pyxel.play(2, 23, loop=False)
                        
            # Enemy
            for gravity in self.app.enemies_gravity:
                if self.scene.judgment is None and gravity.stage != 0 and self.app.player.game_level != 4 and self.collision_check(self.app.player.x + 1, self.app.player.y + 1, 14, 14, gravity.x + 3, gravity.y + 3, 10, 10):
                    self.app.player.tricking_timer += Player.tricking_cooltime[self.app.character]
                    self.app.player.cooltime_timer += 60
                    pyxel.play(2, 23, loop=False)
        
        # # エネミー視点
        # gravity
        # Bullet
        for gravity in self.app.enemies_gravity:
            for bullet in self.app.bullets:
                if ((bullet.type == Bullet.BULLET_PLAYER or bullet.type == Bullet.BULLET_PLAYER_HYPER) and
                    (self.collision_check(gravity.x + 3, gravity.y + 3, 10, 10, bullet.x, bullet.y, 8, 3)) and
                    gravity.stage != 0):
                    self.app.effects.append(Effect(self.app, self.scene, gravity.x + 4, gravity.y - 8, Effect.COIN, 3, 0, False))
                    self.app.effects.append(Effect(self.app, self.scene, gravity.x, gravity.y, Effect.PLAYER_HIT, 0, 0, False))
                    self.app.enemies_gravity.remove(gravity)
                    self.app.bullets.remove(bullet)
                    self.app.player.coin += 3
                    self.app.player.hole_coin += 3
                    pyxel.play(2, 22, loop=False)
                    if self.scene.judgment == Player.JUDGE_FURAKU:
                        self.app.player.judge_killing = True
        # eagle III
        # Bullet
        for eagle in self.app.enemies_eagleIII:
            for bullet in self.app.bullets:
                if ((bullet.type == Bullet.BULLET_PLAYER or bullet.type == Bullet.BULLET_PLAYER_HYPER) and
                    (self.collision_check(eagle.x + 3, eagle.y + 3, 10, 10, bullet.x, bullet.y, 8, 3))):
                    self.app.effects.append(Effect(self.app, self.scene, eagle.x + 4, eagle.y - 8, Effect.COIN, 10, 0, False))
                    self.app.effects.append(Effect(self.app, self.scene, eagle.x, eagle.y, Effect.PLAYER_HIT, 0, 0, False))
                    self.app.enemies_eagleIII.remove(eagle)
                    self.app.bullets.remove(bullet)
                    self.app.player.coin += 10
                    self.app.player.hole_coin += 10
                    pyxel.play(2, 22, loop=False)
                    if self.scene.judgment == Player.JUDGE_FURAKU:
                        self.app.player.judge_killing = True
        
        # # 弾丸視点
        # Hovercraft
        for bullet in self.app.bullets:
            for hover in self.app.hovercrafts:
                if (hover.status == HoverCraft.HOVER_SHIELD and
                    bullet.horizontal == False and
                    bullet.type == Bullet.BULLET_ENEMY and
                    self.collision_check(bullet.x, bullet.y, 8, 3, hover.x, hover.y, 3, 16)):
                    bullet.type = Bullet.BULLET_PLAYER
                    if bullet.dir:
                        bullet.dir = False
                        bullet.x -= 6
                    else:
                        bullet.dir = True
                        bullet.x += 6