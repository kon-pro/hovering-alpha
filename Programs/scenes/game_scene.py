# ゲームエンジンのインポート
import pyxel
# エンティティのインポート
from entities import Player, HoverCraft, Rock, Bullet, Enemy, Effect
# 衝突判定のインポート
from collision import Collision

# ゲーム画面用クラス↓
class GameScene():
    
    def __init__(self, app):
        # アプリケーションの読み込み
        self.app = app
        
    # シーン切替時のリセット処理
    def reset(self):
        pyxel.stop()
        self.started = False
        self.app.scrolling = False
        self.app.inMotion = False
        self.game_timer = 180 * 30
        self.pause_timer = 90
        self.eagle_timer = 0
        
        # ハードモードの設定
        self.hard_enemy_timer = 0
        self.hard_enemy_curtain = 0
        
        # ジャッジメント(トリックによる場面切り替え)
        self.judgment = None
        self.judgment_timer = 0
        self.judgment_infinite = False
        self.judgment_curtain = 0
        
        # ゲームオーバー、ゲームクリア関連設定
        self.clear_flag = False
        self.clear_timer = 0
        self.clear_sound = True
        self.clear_curtain = 0
        self.gameover_flag = False
        self.gameover_timer = 0
        
        # プレイヤー、ホバークラフトの発生
        Player(self.app, self, 30, self.app.ground_y - 26, True)
        self.app.hovercrafts.append(HoverCraft(self.app, self.app.player.x, self.app.player.y + 16, True, HoverCraft.HOVER_RIDDEN))
        # 衝突判定の実行
        self.collision_execute = {
            "collision":Collision(self.app, self)
        }
    
    # モブ全削除処理
    def mob_reset(self):
        self.app.hovercrafts = []
        self.app.rocks = []
        self.app.bullets = []
        self.app.enemies_gravity = []
        self.app.enemies_eagleIII = []
        self.app.effects = []
        
    # ホバークラフトをプレイヤーの位置に設定
    def hover_reset(self):
        for hover in self.app.hovercrafts:
            if hover.status != HoverCraft.HOVER_SHIELD:
                hover.hover_status = HoverCraft.HOVER_RIDDEN
                hover.x = self.app.player.x
                hover.y = self.app.player.y + 16
                self.app.player.landing = True
                
    # ゲーム画面の更新
    def update(self):
        
        # ゲーム開始時の処理
        if self.pause_timer > 0:
            if self.started == False:
                self.app.inMotion = False
                if self.pause_timer == 90:
                    pyxel.playm(1, loop=False)
            self.pause_timer = max(self.pause_timer - 1, 0)
        elif self.gameover_flag == False and self.clear_flag == False:
            if self.started == False:
                pyxel.stop()
                pyxel.playm(3, loop=True)
            self.started = True
            self.app.inMotion = True
        
        # ゲーム動作中の処理
        if self.app.inMotion:
            # エフェクト(構造物)の発生
            if pyxel.frame_count % 150 == 0:
                self.i = pyxel.rndi(0, 2)
                if self.i == 0:
                    self.app.effects.append(Effect(self.app, self, -16, pyxel.rndi(0, pyxel.height - 40), Effect.CLOUD, pyxel.rndi(0, 5), self.i, True))
                if self.i == 1:
                    self.app.effects.append(Effect(self.app, self, pyxel.width, pyxel.rndi(0, pyxel.height - 40), Effect.CLOUD, pyxel.rndi(0, 5), self.i, True))
                if self.i == 2:
                    self.app.effects.append(Effect(self.app, self, pyxel.rndi(0, pyxel.width - 16), pyxel.height + 4, Effect.CLOUD, pyxel.rndi(0, 5), self.i, True))
            
            # タイマー処理
            if self.started == False:
                self.started = True
            if self.hard_enemy_timer > 0:
                self.hard_enemy_timer = max(self.hard_enemy_timer - 1, 0)
            if self.gameover_flag == False:
                self.game_timer = max(self.game_timer - 1, 0)
            
            # グラビティの発生
            if ((self.app.enemies_gravity.__len__() < 2 and self.game_timer <= 60 * 30) or
                (self.app.enemies_gravity.__len__() < 1 and self.game_timer > 60 * 30)):
                self.app.enemies_gravity.append(Enemy(self.app, self, pyxel.rndi(self.app.left_x + 4, self.app.right_x - 14), pyxel.rndi(self.app.ceiling_y, pyxel.height // 3), True, True, Enemy.GRAVITY, 90, False))
                
            # イーグル3世の出没処理
            if self.game_timer <= 120 * 30:
                self.eagle_timer = max(self.eagle_timer - 1, 0)
                if self.eagle_timer <= 0:
                    self.eagle_timer += 990
                    if pyxel.rndi(0, 1) == 0:
                        self.app.enemies_eagleIII.append(Enemy(self.app, self, -16, pyxel.rndi(self.app.ceiling_y, pyxel.height // 2), True, False, Enemy.EAGLE_III, 0, False))
                    else:
                        self.app.enemies_eagleIII.append(Enemy(self.app, self, pyxel.width, pyxel.rndi(self.app.ceiling_y, pyxel.height // 2), False, False, Enemy.EAGLE_III, 0, False))
            
            # 流石の発生
            if pyxel.frame_count % 45 == 0:
                if pyxel.rndi(0, 1) == 0:
                    self.app.rocks.append(Rock(self.app, -8, pyxel.rndi(self.app.ceiling_y, self.app.ground_y), True, True, Rock.QUESTION))
                else:
                    self.app.rocks.append(Rock(self.app, pyxel.width, pyxel.rndi(self.app.ceiling_y, self.app.ground_y), False, False, Rock.QUESTION))
            
            # ジャッジメント効果時間有限/無限の設定
            if self.judgment_infinite:
                pass
            else:
                if self.judgment_timer > 0:
                    self.judgment_timer = max(self.judgment_timer - 1, 0)
            
            # 各エンティティの更新
            self.app.player.update()
            for hover in self.app.hovercrafts:
                hover.update()
            for bullet in self.app.bullets:
                bullet.update()
            for rock in self.app.rocks:
                rock.update()
            for gravity in self.app.enemies_gravity:
                gravity.update()
            for eagle in self.app.enemies_eagleIII:
                eagle.update()
                
            # 衝突判定
            self.collision_execute["collision"].update()
            
        # ゲームクリア時の処理
        if self.game_timer <= 0:
            self.clear_flag = True
            self.app.inMotion = False
        if self.clear_flag:
            self.judgment = None
            for gravity in self.app.enemies_gravity:
                self.app.effects.append(Effect(self.app, self, gravity.x, gravity.y, Effect.PLAYER_HIT, 0, 0, False))
            for eagle in self.app.enemies_eagleIII:
                self.app.effects.append(Effect(self.app, self, eagle.x, eagle.y, Effect.PLAYER_HIT, 0, 0, False))
            self.mob_reset()
            self.clear_timer = min(self.clear_timer + 1, 30)
            if self.clear_timer >= 30:
                self.app.scene_toggle("game_clear")
        
        # 強制ゲームオーバー処理
        if self.started and pyxel.btnp(pyxel.KEY_SPACE):
            self.gameover_flag = True
            self.app.inMotion = False
            
        # ゲームオーバー処理
        if self.gameover_flag:
            pyxel.stop()
            self.gameover_timer = min(self.gameover_timer + 1, 90)
        if self.gameover_timer >= 90:
            self.mob_reset()
            self.app.scene_toggle("game_over")
        
    # ゲーム画面の描画
    def draw(self):
        
        # ハードモード処理
        if self.hard_enemy_timer > 0:
            if self.hard_enemy_timer < 10:
                self.hard_enemy_curtain = max(self.hard_enemy_curtain - 1, 0)
            else:
                self.hard_enemy_curtain = min(self.hard_enemy_curtain + 1, 10)
            pyxel.dither(self.hard_enemy_curtain / 10)
            pyxel.rect(0, 0, pyxel.width, pyxel.height, pyxel.COLOR_PURPLE)
            pyxel.dither(1)
        
        # ジャッジメント処理(ジャッジメントについては同モジュール29行目を参照)
        if self.judgment is not None:
            if self.judgment_timer > 10:
                self.judgment_curtain = min(self.judgment_curtain + 1, 10)
            else:
                self.judgment_curtain = max(self.judgment_curtain - 1, 0)
            pyxel.dither(self.judgment_curtain / 10)
            if self.judgment == Player.JUDGE_MR_SHADOW:
                pyxel.rect(0, 0, pyxel.width, pyxel.height, pyxel.COLOR_GRAY)
            elif self.judgment == Player.JUDGE_FURAKU:
                for i in range(0, pyxel.width // 30):
                    pyxel.rect(i * 30, 0, 10, pyxel.height, pyxel.COLOR_ORANGE)
                    pyxel.rect(i * 30 + 10, 0, 10, pyxel.height, pyxel.COLOR_GREEN)
                    pyxel.rect(i * 30 + 20, 0, 10, pyxel.height, pyxel.COLOR_BLACK)
            pyxel.dither(1)
        
        # 雲の描画
        for i in range(0, pyxel.width // 16):
            pyxel.blt(i * 16, pyxel.height - 16, 0, 0, 128, 16, 16, pyxel.COLOR_BLACK)
        
        # 各エンティティの描画
        for hover in self.app.hovercrafts:
            hover.draw()
        for bullet in self.app.bullets:
            if self.judgment is not None and bullet.type == Bullet.BULLET_ENEMY:
                pass
            else:
                bullet.draw()
        if self.judgment is None:
            for rock in self.app.rocks:
                rock.draw()
            for gravity in self.app.enemies_gravity:
                gravity.draw()
            for eagle in self.app.enemies_eagleIII:
                eagle.draw()
        
        # ジャッジメントの制限時間の表示(ジャッジメントについては同モジュール29行目を参照)
        elif self.judgment_timer is not None:
            pyxel.rect(pyxel.width // 2 - 21, pyxel.height - 11, 42, 7, pyxel.COLOR_BLACK)
            if self.judgment == Player.JUDGE_MR_SHADOW:
                pyxel.rect(pyxel.width // 2 - 20, pyxel.height - 10, self.judgment_timer * 40 // Player.judgment_time[0], 5, pyxel.COLOR_YELLOW)
            
        # プレイヤーの描画
        if self.app.player is not None:
            if self.gameover_flag == False:
                self.app.player.draw()
            elif self.gameover_timer % 30 <= 10:
                pyxel.blt(self.app.player.x, self.app.player.y, 0, Player.player_img_bank[0][self.app.character], Player.player_img_bank[2][3], 16, 16, pyxel.COLOR_PINK)
        
        # スタート合図の描画
        if self.started == False:
            if 60 <= self.pause_timer <= 90:
                pyxel.text(pyxel.width // 2 - 15, pyxel.height // 2 - 3, "READY..?", pyxel.COLOR_RED)
            elif 0 < self.pause_timer <= 30:
                pyxel.text(pyxel.width // 2 - 17, pyxel.height // 2 - 3, "Hovering!", pyxel.COLOR_RED)
        
        # 警告表示
        if 118 * 30 <= self.game_timer <= 120 * 30:
            pyxel.text(pyxel.width // 2 - 35, 40, "- EAGLE CROSSING -", pyxel.COLOR_RED)
            if self.game_timer == 120 * 30:
                pyxel.play(2, 23, loop=False)
        elif 58 * 30 <= self.game_timer <= 60 * 30:
            pyxel.text(pyxel.width // 2 - 37, 40, "- DOUBLE GRAVITY! -", pyxel.COLOR_RED)
            if self.game_timer == 60 * 30:
                pyxel.play(2, 23, loop=False)
        
        # 残り時間の表示
        pyxel.text(pyxel.width // 2 - 10, 10, f"{(self.game_timer // 30) // 60:02}:{(self.game_timer // 30) % 60:02}", pyxel.COLOR_WHITE)
        
        # 操作説明の表示
        pyxel.blt(5, pyxel.height - 40, 1, 0, 16, 20, 32, pyxel.COLOR_BLACK)
        pyxel.blt(pyxel.width - 13, pyxel.height - 40 + 11, 1, 16, 56, 8, 8, pyxel.COLOR_BLACK)
        pyxel.blt(5 + 13, pyxel.height - 40, 1, 16, 48, 8, 8, pyxel.COLOR_BLACK)
        if pyxel.btn(pyxel.KEY_W):
            pyxel.blt(5, pyxel.height - 40, 1, 0, 48, 8, 8, pyxel.COLOR_BLACK)
        if pyxel.btn(pyxel.KEY_S):
            pyxel.blt(5, pyxel.height - 40 + 24, 1, 0, 56, 8, 8, pyxel.COLOR_BLACK)
        if pyxel.btn(pyxel.KEY_D) and self.app.player.player_bullet > 0:
            pyxel.blt(5 + 13, pyxel.height - 40 + 12, 1, 8, 48, 8, 8, pyxel.COLOR_BLACK)
        if pyxel.btn(pyxel.KEY_K) or self.app.player.tricking:
            pyxel.blt(pyxel.width - 13, pyxel.height - 40 + 11, 1, 8, 56, 8, 8, pyxel.COLOR_BLACK)
        if pyxel.btn(pyxel.KEY_E):
            pyxel.blt(5 + 13, pyxel.height - 40, 1, 24, 48, 8, 8, pyxel.COLOR_BLACK)