# ゲームエンジンのインポート
import pyxel

# エフェクトクラス↓
class Effect:
    # 雲
    CLOUD = "cloud"
    # プレイヤー
    PLAYER_HIT = "player_hit"
    PLAYER_TRICKING = "tricking"
    PLAYER_LEVELUP = "level_up"
    # エネミー
    ENEMY_HIT = "enemy_hit"
    # コイン
    COIN = "coin"
    
    def __init__(self, app, scene, x, y, type, stage, count, behind):
        # アプリケーション・場面読み込み＆その他定義
        self.app = app
        self.scene = scene
        self.x = x
        self.y = y
        self.type = type
        self.stage = stage
        self.count = count
        self.behind = behind
    
    # エフェクトの更新
    def update(self):
        # 弾丸の衝撃
        if self.type == Effect.PLAYER_HIT or self.type == Effect.ENEMY_HIT:
            if self.type == Effect.ENEMY_HIT:
                self.x = self.app.player.x
                self.y = self.app.player.y
            self.count = min(self.count + 1, 5)
            if self.count >= 5:
                if self.stage == 1:
                    self.app.effects.remove(self)
                self.stage += 1
                self.count = 0
        # トリック・レベルアップ時の☆印
        elif self.type == Effect.PLAYER_TRICKING or self.type == Effect.PLAYER_LEVELUP:
            self.count += 1
            if self.count >= 15:
                self.app.effects.remove(self)
        elif self.type == Effect.COIN:
            self.count += 1
            if self.count == 5:
                self.y -= 2
            if self.count >= 30:
                self.app.effects.remove(self)
        # 雲・構造物
        elif self.type == Effect.CLOUD:
            if self.app.scrolling:
                self.y += 1
            if self.app.inMotion or self.app.current_scene == "start":
                if self.count == 0:
                    self.x += 1
                elif self.count == 1:
                    self.x -= 1
                elif self.count == 2:
                    self.y -= 1
            if self.x < -20 or self.x > pyxel.width + 4 or self.y < -36 or self.y > pyxel.height + 8:
                self.app.effects.remove(self)

    # エフェクトの描画
    def draw(self):
        if self.type == Effect.PLAYER_HIT:
            if self.app.player.game_level == 4:
                if self.stage == 0:
                    pyxel.blt(self.x, self.y, 0, 32, 64, 16, 16, pyxel.COLOR_BLACK)
                elif self.stage == 1:
                    pyxel.blt(self.x, self.y, 0, 32, 80, 16, 16, pyxel.COLOR_BLACK)
            else:
                if self.stage == 0:
                    pyxel.blt(self.x, self.y, 0, 16, 64, 16, 16, pyxel.COLOR_BLACK)
                elif self.stage == 1:
                    pyxel.blt(self.x, self.y, 0, 16, 80, 16, 16, pyxel.COLOR_BLACK)
        elif self.type == Effect.ENEMY_HIT:
            if self.stage == 0:
                pyxel.blt(self.x, self.y, 0, 48, 64, 16, 16, pyxel.COLOR_PINK)
            elif self.stage == 1:
                pyxel.blt(self.x, self.y, 0, 48, 80, 16, 16, pyxel.COLOR_PINK)
        elif self.type == Effect.PLAYER_TRICKING:
            if 0 <= self.count < 5:
                pyxel.blt(self.x, self.y, 0, 16, 96, 16, 16, pyxel.COLOR_BLACK)
            elif 5 <= self.count < 10:
                pyxel.blt(self.x, self.y, 0, 32, 96, 16, 16, pyxel.COLOR_BLACK)
            elif 10 <= self.count < 15:
                pyxel.blt(self.x, self.y, 0, 48, 96, 16, 16, pyxel.COLOR_BLACK)
        elif self.type == Effect.PLAYER_LEVELUP:
            if self.app.player.game_level <= 3:
                if 0 <= self.count < 5: 
                    pyxel.blt(self.x, self.y, 0, 16, 112, 16, 16, pyxel.COLOR_BLACK)
                elif 5 <= self.count < 10:
                    pyxel.blt(self.x, self.y, 0, 32, 112, 16, 16, pyxel.COLOR_BLACK)
                elif 10 <= self.count < 15:
                    pyxel.blt(self.x, self.y, 0, 48, 112, 16, 16, pyxel.COLOR_BLACK)
            else:
                if 0 <= self.count < 5: 
                    pyxel.blt(self.x, self.y, 0, 16, 128, 16, 16, pyxel.COLOR_BLACK)
                elif 5 <= self.count < 10:
                    pyxel.blt(self.x, self.y, 0, 32, 128, 16, 16, pyxel.COLOR_BLACK)
                elif 10 <= self.count < 15:
                    pyxel.blt(self.x, self.y, 0, 48, 128, 16, 16, pyxel.COLOR_BLACK)
        elif self.type == Effect.COIN:
            if self.stage < 0:
                pyxel.text(self.x, self.y, f"{self.stage}", pyxel.COLOR_RED)
            else:
                pyxel.text(self.x, self.y, f"+{self.stage}", pyxel.COLOR_YELLOW)
        elif self.type == Effect.CLOUD:
            if self.stage == 0:
                pyxel.blt(self.x, self.y, 0, 16, 144, 16, 35, pyxel.COLOR_BLACK)
            elif self.stage == 1:
                if self.count == 2:
                    pyxel.blt(self.x, self.y, 0, 32, 144, 16, 35, pyxel.COLOR_BLACK)
                else:
                    pyxel.blt(self.x, self.y, 0, 128, 152, 32, 16, pyxel.COLOR_BLACK)
            elif self.stage == 2:
                if self.count == 2:
                    pyxel.blt(self.x, self.y, 0, 48, 144, 16, 35, pyxel.COLOR_BLACK)
                else:
                    pyxel.blt(self.x, self.y, 0, 128, 168, 16, 16, pyxel.COLOR_BLACK)
            elif self.stage == 3:
                pyxel.blt(self.x, self.y, 0, 64, 144, 16, 35, pyxel.COLOR_BLACK)
            elif self.stage == 4:
                pyxel.blt(self.x, self.y, 0, 80, 144, 16, 35, pyxel.COLOR_BLACK)
            elif self.stage == 5:
                if (pyxel.frame_count // 5) % 2 == 0:
                    pyxel.blt(self.x, self.y, 0, 96, 144, 16, 35, pyxel.COLOR_BLACK)
                elif (pyxel.frame_count // 5) % 2 == 1:
                    pyxel.blt(self.x, self.y, 0, 112, 144, 16, 35, pyxel.COLOR_BLACK)