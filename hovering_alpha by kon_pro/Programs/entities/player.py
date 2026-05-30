# ゲームエンジンのインポート
import pyxel
# エンティティのインポート
from entities.hovercraft import HoverCraft
from entities.bullet import Bullet
from entities.effect import Effect

# プレイヤークラス↓
class Player:
    # キャラクター
    FLOATY = 0
    MR_SHADOW = 1
    TELEBOT = 2
    TENKUZA_FURAKU = 3
    
    # キャラクター固有値↓
    # イメージバンク座標
    player_img_bank = [
        [16, 48, 80, 112], # x(dir=true), キャラクター毎
        [32, 64, 96, 128], # x(dir=false), キャラクター毎
        [0, 16, 32, 48] # y, コマ毎
    ]
    hovering_timer = [30, 45, 15, 20]
    tricking_cooltime = [150, 450, 300, 210]
    judgment_time = [150, 11]
    
    # ジャッジメント
    JUDGE_MR_SHADOW = "MR.SHADOW"
    JUDGE_FURAKU = "FURAKU"
    
    # ダメージステータス
    DAMAGE_COIN1 = "1"
    DAMAGE_COIN5 = "5"
    DAMAGE_COIN10 = "10"
    DAMAGE_SEVERE = "severe"
    DAMAGE_GAMEOVER = "gameover"
    
    def __init__(self, app, scene, x, y, dir):
        # アプリケーション・場面読み込み＆その他定義
        self.app = app
        self.scene = scene
        self.x = x
        self.y = y
        self.dir = dir
        self.vy = 0
        self.landing = True
        self.hovering = False
        self.hovering_counter = -1
        self.free_motion = False
        self.tricking = False
        self.tricking_able = False
        
        self.game_level = 1
        self.coin = 0
        self.hole_coin = 0
        self.hyper_count = 0
        
        self.player_bullet = 3
        self.player_bullet_cooltime_timer = 0
        self.cooltime_timer = 0
        self.tricking_timer = Player.tricking_cooltime[self.app.character]
        
        # 自機をアプリケーションに登録
        self.app.player = self
        
    # タイマー処理
    def timer_count(self, timer, calc):
        if calc:
            return timer + 1
        elif timer > 0:
            return max(timer - 1, 0)
        
    # レベルアップコイン必要量
    def level_up_coins_require(self):
        if self.game_level == 1:
            return 20
        elif self.game_level == 2:
            return 30
        elif self.game_level == 3:
            return 60
    
    # レベルアップコイン消費量
    def level_up_coins_delete(self):
        if self.game_level == 1:
            return 10
        elif self.game_level == 2:
            return 30
        elif self.game_level == 3:
            return 50
        
    # ジャンプの強さ
    def player_jump_level(self):
        if 1 <= self.game_level <= 3:
            return 4 + self.game_level
        else:
            return 0
    
    # 弾丸発射のクールタイム
    def player_bullet_cooltime(self):
        if self.game_level == 1:
            return 45
        elif self.game_level <= 3:
            return 30
        else:
            return 0
        
    # ダメージ処理
    def player_damaged(self, status):
        self.app.effects.append(Effect(self.app, self.scene, self.x, self.y, Effect.ENEMY_HIT, 0, 0, False))
        if status != Player.DAMAGE_COIN1:
            self.cooltime_timer = 90
        if status == Player.DAMAGE_COIN1:
            if self.coin >= 1:
                self.coin -= 1
                self.hole_coin -= 1
            else:
                self.player_gameover()
        elif status == Player.DAMAGE_COIN5:
            if self.coin >= 5:
                self.coin -= 5
                self.hole_coin -= 5
                self.cooltime_timer = 90
            else:
                self.player_gameover()
        elif status == Player.DAMAGE_COIN10:
            if self.coin >= 10:
                self.coin -= 10
                self.hole_coin -= 10
                self.cooltime_timer = 90
            else:
                self.player_gameover()
        elif status == Player.DAMAGE_SEVERE:
            if self.game_level >= 2:
                self.game_level -= 1
                self.coin = 0
                self.hole_coin = max(self.hole_coin - 30, 0)
            else:
                self.player_gameover()
                
    # ゲームオーバー処理
    def player_gameover(self):
        self.scene.gameover_flag = True
        self.app.inMotion = False
        
    # キャラクター「天空座浮楽」のプロパティ処理
    def property_furaku(self):
        self.x = pyxel.width // 2 - 8
        self.y = self.app.ceiling_y + 4
        self.scene.pause_timer = 30
        if self.game_level != 4:
            self.cooltime_timer = 90
        self.app.hovercrafts.append(HoverCraft(self.app, self.x, self.y + 16, self.dir, HoverCraft.HOVER_RIDDEN))
        
    # プレイヤーの更新
    def update(self):
        
        if self.app.inMotion:
            
            # タイマー管理
            if self.cooltime_timer > 0:
                self.cooltime_timer = self.timer_count(self.cooltime_timer, False)
            if self.hovering_counter > 0:
                self.hovering_counter = self.timer_count(self.hovering_counter, False)
            if self.tricking_timer > 0:
                self.tricking_timer = self.timer_count(self.tricking_timer, False)
            if self.hyper_count > 0:
                self.hyper_count = self.timer_count(self.hyper_count, False)
            if self.player_bullet_cooltime_timer > 0:
                self.player_bullet_cooltime_timer = self.timer_count(self.player_bullet_cooltime_timer, False)
            else:
                self.player_bullet = min(self.player_bullet + 1, 3)
                if self.player_bullet < 3:
                    self.player_bullet_cooltime_timer = self.player_bullet_cooltime()
                
            # ジャンプグラビティ
            if pyxel.frame_count % 2 == 0:
                self.jump_gravity = True
            else:
                self.jump_gravity = False
                
            # レベル管理
            self.coin_delete = self.level_up_coins_delete()
            if self.game_level <= 3 and self.coin >= self.level_up_coins_require():
                if pyxel.btnp(pyxel.KEY_E):
                    self.app.effects.append(Effect(self.app, self.scene, self.x + 4, self.y - 8, Effect.COIN, -1 * self.coin_delete, 0, False))
                    self.app.effects.append(Effect(self.app, self.scene, self.x, self.y, Effect.PLAYER_LEVELUP, 0, 0, False))
                    if self.game_level == 3:
                        pyxel.play(2, 25, loop=False)
                    else:
                        pyxel.play(2, 24, loop=False)
                    self.game_level = min(self.game_level + 1, 4)
                    self.coin = self.coin - self.coin_delete
                    if self.game_level == 4:
                        self.hyper_count = 300
            elif self.game_level == 4 and self.hyper_count <= 0:
                self.game_level = 3
                
            # トリック管理
            
            # トリック発動可能条件
            if ((self.tricking == False and self.tricking_timer <= 0 and self.game_level <= 3 and self.hovering == False) and
                ((self.app.character == Player.FLOATY and self.landing == False) or 
                 (self.app.character == Player.MR_SHADOW) or
                 (self.app.character == Player.TELEBOT) or
                 (self.app.character == Player.TENKUZA_FURAKU))):
                self.tricking_able = True
            else:
                self.tricking_able = False
                
            # トリック発動時の処理
            if pyxel.btnp(pyxel.KEY_K) and self.tricking_timer <= 0 and self.tricking_able:
                pyxel.play(2, 24, loop=False)
                self.app.effects.append(Effect(self.app, self.scene, self.x + 4, self.y - 8, Effect.COIN, 7, 0, False))
                self.app.effects.append(Effect(self.app, self.scene, self.x, self.y, Effect.PLAYER_TRICKING, 0, 0, False))
                self.coin += 7
                self.hole_coin += 7
                # FLOATY
                if self.app.character == Player.FLOATY:
                    self.tricking = True
                    self.tricking_timer = Player.tricking_cooltime[Player.FLOATY]
                    for hover in self.app.hovercrafts.copy():
                        if hover.status == HoverCraft.HOVER_RIDDEN:
                            hover.status = HoverCraft.HOVER_NONE
                    if self.app.hovercrafts.__len__() >= 3:
                        self.app.hovercrafts.clear()
                        self.app.hovercrafts.append(HoverCraft(self.app, self.x, self.y + 32, self.dir, HoverCraft.HOVER_RIDDEN))
                    
                    # シールド発生
                    if self.dir:
                        self.app.hovercrafts.append(HoverCraft(self.app, self.x + 16, self.y, self.dir, HoverCraft.HOVER_SHIELD))
                        self.dir = False
                    else:
                        self.app.hovercrafts.append(HoverCraft(self.app, self.x - 3, self.y, self.dir, HoverCraft.HOVER_SHIELD))
                        self.dir = True
                    self.vy = 5
                # MR_SHADOW
                elif self.app.character == Player.MR_SHADOW:
                    self.tricking = True
                    self.scene.judgment = Player.JUDGE_MR_SHADOW
                    self.scene.judgment_timer = Player.judgment_time[0]
                    self.free_motion = True
                # TELEBOT
                elif self.app.character == Player.TELEBOT:
                    self.tricking = True
                    self.tricking_timer = Player.tricking_cooltime[Player.TELEBOT]
                    self.x = pyxel.rndi(self.app.left_x + 8, self.app.right_x - 8)
                    self.y = pyxel.rndi(self.app.ceiling_y + 4, self.app.ground_y - 20)
                    for hover in self.app.hovercrafts.copy():
                        if hover.status == HoverCraft.HOVER_RIDDEN:
                            hover.x = self.x
                            hover.y = self.y + 16
                    if pyxel.rndi(0, 1) == 0:
                        if self.dir:
                            self.dir = False
                        else:
                            self.dir = True
                # TENKUZA_FURAKU
                elif self.app.character == Player.TENKUZA_FURAKU:
                    self.tricking = True
                    self.landing = False
                    self.scene.judgment = Player.JUDGE_FURAKU
                    self.scene.judgment_timer = Player.judgment_time[1]
                    self.scene.judgment_infinite = True
                    self.scene.pause_timer = 30
                    self.app.bullets = []
                    self.judge_killing = False
                    self.x = pyxel.width // 2 - 8
                    self.y = self.app.ceiling_y + 4
                    if pyxel.rndi(0, 1) == 0:
                        self.dir = True
                    else:
                        False
                    self.app.hovercrafts = []
            
            # トリック中の処理
            if self.tricking:
                if (self.app.character == Player.FLOATY and self.vy < 0):
                    self.tricking = False
                    self.tricking_timer = Player.tricking_cooltime[self.app.character]
                elif self.app.character == Player.MR_SHADOW and self.scene.judgment_timer <= 0:
                    self.scene.judgment = None
                    self.tricking = False
                    self.tricking_timer = Player.tricking_cooltime[self.app.character]
                    self.free_motion = False
                    self.cooltime_timer = 30
                elif self.app.character == Player.TELEBOT:
                    self.tricking = False
                    self.tricking_timer = Player.tricking_cooltime[self.app.character]
                elif self.app.character == Player.TENKUZA_FURAKU:
                    if pyxel.btnp(pyxel.KEY_W):
                        self.dir = True
                    elif pyxel.btnp(pyxel.KEY_S):
                        self.dir = False
                    if self.judge_killing or self.y > pyxel.height:
                        self.scene.judgment_infinite = False
                    if self.scene.judgment_timer <= 0:
                        self.scene.judgment = None
                        self.tricking = False
                        self.tricking_timer = Player.tricking_cooltime[self.app.character]
                        if self.judge_killing:
                            self.game_level = 4
                            self.hyper_count = 150
                            pyxel.play(2, 25, loop=False)
                            self.property_furaku()
                        elif self.coin >= 5:
                            self.app.effects.append(Effect(self.app, self.scene, self.x + 4, self.y - 8, Effect.COIN, -5, 0, False))
                            self.player_damaged(Player.DAMAGE_COIN5)                        
                        
            
            # 移動処理
            
            # x方向の移動
            if self.dir:
                if self.game_level == 4:
                    self.x += 2
                else:
                    self.x += 1
            else:
                if self.game_level == 4:
                    self.x -= 2
                else:
                    self.x -= 1
                    
            # 体の向き
            if self.x <= self.app.left_x:
                self.dir = True
            elif self.x >= self.app.right_x - 16:
                self.dir = False
            
            # スクロール処理
            if self.landing and self.y <= pyxel.height // 2 + 20 and self.game_level <= 3 and self.free_motion == False:
                self.app.scrolling = True
            else:
                self.app.scrolling = False
                
            if self.app.scrolling:
                self.y += 1
            
            if self.game_level == 4 or self.free_motion:
                # ハイパーブースト状態時、フリーモーション時の移動
                if pyxel.btn(pyxel.KEY_W):
                    self.y = max(self.y - 2, self.app.ceiling_y)
                elif pyxel.btn(pyxel.KEY_S):
                    self.y = min(self.y + 2, self.app.ground_y - 20)
            else:
                if self.landing:
                    self.vy = 0
                    self.hovering_counter = -1
                    if pyxel.btnp(pyxel.KEY_W):
                        self.landing = False
                        self.vy = self.player_jump_level()
                        self.y -= self.vy
                else:
                    if pyxel.btnp(pyxel.KEY_S) and self.hovering_counter == -1 and self.tricking == False:
                        self.hovering = True
                        self.hovering_counter = Player.hovering_timer[self.app.character]
                    if self.hovering_counter <= 0:
                        self.hovering = False
                    if self.hovering:
                        self.vy = 0
                    else:
                        self.y -= self.vy
                        if self.jump_gravity:
                            if self.app.character == Player.TENKUZA_FURAKU:
                                self.vy = max(self.vy - 1, -1)
                            else:
                                self.vy = max(self.vy - 1, -2)
                                
            # 弾丸の発射
            if pyxel.btnp(pyxel.KEY_D) and self.player_bullet > 0:
                self.player_bullet = max(self.player_bullet - 1, 0)
                if self.player_bullet_cooltime_timer == 0:
                    self.player_bullet_cooltime_timer = self.player_bullet_cooltime()
                    
                if self.game_level == 4:
                    for i in range(0, 5):
                        self.app.bullets.append(Bullet(self.app, self.scene, self.x + 4, self.y - 10 + 8 * i, self.dir, False, Bullet.BULLET_PLAYER_HYPER))
                else:
                    self.app.bullets.append(Bullet(self.app, self.scene, self.x + 4, self.y + 6, self.dir, False, Bullet.BULLET_PLAYER))
            
            # 落下時
            if self.y > pyxel.height + 4:
                # 浮楽のプロパティ
                if self.app.character == Player.TENKUZA_FURAKU:
                    self.property_furaku()
                else:
                    self.player_gameover()
                
            # デバッグモード処理
            if self.app.debug_mode:
                if pyxel.btnp(pyxel.KEY_U):
                    self.game_level = min(self.game_level + 1, 3)
                elif pyxel.btnp(pyxel.KEY_I):
                    self.game_level = max(self.game_level - 1, 1)
                elif pyxel.btnp(pyxel.KEY_P):
                    self.coin += 10
                    self.hole_coin += 10
    
    # プレイヤーの描画
    def draw(self):
        
        pyxel.text(11, 10, f"COIN:{self.coin:4}", pyxel.COLOR_BLACK)
        pyxel.text(10, 10, f"COIN:{self.coin:4}", pyxel.COLOR_YELLOW)
        
        # プレイヤーの表示
        if self.game_level == 4:
            # 炎の表示
            if (pyxel.frame_count // 5) % 3 == 0:
                pyxel.blt(self.x, self.y - 3, 0, 0, 72, 16, 16, pyxel.COLOR_BLACK)
            elif (pyxel.frame_count // 5) % 3 == 1:
                pyxel.blt(self.x, self.y - 3, 0, 0, 88, 16, 16, pyxel.COLOR_BLACK)
            elif (pyxel.frame_count // 5) % 3 == 2:
                pyxel.blt(self.x, self.y - 3, 0, 0, 104, 16, 16, pyxel.COLOR_BLACK)
        
        if self.cooltime_timer > 0 and pyxel.frame_count % 30 < 10:
            pass
        else:
            if self.dir:
                    pyxel.blt(self.x, self.y, 0, Player.player_img_bank[0][self.app.character], Player.player_img_bank[2][(pyxel.frame_count // 5) % 3], 16, 16, pyxel.COLOR_BLACK)
            else:
                    pyxel.blt(self.x, self.y, 0, Player.player_img_bank[1][self.app.character], Player.player_img_bank[2][(pyxel.frame_count // 5) % 3], 16, 16, pyxel.COLOR_BLACK)
        
        # アクセサリ(弾丸リロード、レベル、ホバリング時のライン表示)
        if self.game_level <= 3 and self.scene.clear_flag == False:
            
            pyxel.rect(self.x + 8, self.y - 9, 7, 7, pyxel.COLOR_DARK_BLUE)
            if self.tricking_able:
                pyxel.text(self.x + 10, self.y - 8, f"{self.game_level}", pyxel.COLOR_LIME)
            else:
                if self.tricking == False:
                    pyxel.rect(self.x + 8, self.y - 9, 7 * (1 - self.tricking_timer / Player.tricking_cooltime[self.app.character]), 7, pyxel.COLOR_LIME)
                pyxel.text(self.x + 10, self.y - 8, f"{self.game_level}", pyxel.COLOR_RED)
            
            if self.coin >= self.level_up_coins_require():
                if self.game_level == 3:
                    pyxel.text(self.x + 14, self.y - 8, "!", pyxel.COLOR_RED)
                else:
                    pyxel.text(self.x + 14, self.y - 8, "!", pyxel.COLOR_YELLOW)
            
            if self.player_bullet >= 3:
                pyxel.blt(self.x, self.y - 2 - 2 * 3, 0, 8, 3, 4, 1, pyxel.COLOR_BLACK)
            if self.player_bullet >= 2:
                pyxel.blt(self.x, self.y - 2 - 2 * 2, 0, 8, 3, 4, 1, pyxel.COLOR_BLACK)
            if self.player_bullet >= 1:
                pyxel.blt(self.x, self.y - 2 - 2 * 1, 0, 8, 3, 4, 1, pyxel.COLOR_BLACK)
                
        elif self.game_level == 4:
            pyxel.text(self.x + 4, self.y - 9, f"{self.hyper_count // 30 + 1:02}!", pyxel.COLOR_YELLOW)
        
        if self.hovering:
            pyxel.line(self.x, self.y + 16, self.x + self.hovering_counter * 16 // Player.hovering_timer[self.app.character], self.y + 16, pyxel.COLOR_LIME)