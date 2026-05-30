# ゲームエンジンのインポート
import pyxel
# プレイヤーのインポート
from entities import Player

# キャラクター選択画面用クラス↓
class CharacterScene():
    def __init__(self, app):
        # アプリケーション、画像の読み込み
        self.app = app
        self.img0 = pyxel.Image(64, 64)
        self.img1 = pyxel.Image(64, 64)
        self.img2 = pyxel.Image(64, 64)
        self.img3 = pyxel.Image(64, 64)
        self.img0.load(x=0, y=0, filename="assets/floaty.png")
    
    # シーン切替時のリセット処理
    def reset(self):
        pyxel.stop()
        pyxel.playm(2, loop=True)
        self.app.button = self.app.character
    
    # キャラクター選択画面の更新
    def update(self):
        # ボタン選択処理
        if pyxel.btnp(pyxel.KEY_S):
            self.app.button = min(self.app.button + 1, 5)
        elif pyxel.btnp(pyxel.KEY_W):
            self.app.button = max(self.app.button - 1, 0)
        
        # ボタン決定処理
        if pyxel.btnr(pyxel.KEY_D):
            if self.app.button <= 3:
                # キャラクター設定
                self.app.character = self.app.button
            # スタート画面切り替え
            self.app.scene_toggle("start")
            
    # キャラクター選択画面の描画
    def draw(self):
        
        if self.app.button <= 3:
            # プレイヤー表示
            pyxel.rect(10, pyxel.height - 14 - 30, 30, 30, pyxel.COLOR_CYAN)
            pyxel.blt(17, pyxel.height - 14 - 30 + 7, 0, Player.player_img_bank[0][self.app.button], Player.player_img_bank[2][(pyxel.frame_count // 5) % 3], 16, 16, pyxel.COLOR_BLACK)
            # プレイヤー名
            pyxel.rect(50, 10, pyxel.width - 60, 30, pyxel.COLOR_CYAN)
            if self.app.button == Player.FLOATY:
                pyxel.text(80, 20, "フローティ/FLOATY", pyxel.COLOR_BLACK, self.app.jp_font)
            elif self.app.button == Player.MR_SHADOW:
                pyxel.text(80, 20, "ミスターシャドウ/MR.SHADOW", pyxel.COLOR_BLACK, self.app.jp_font)
            elif self.app.button == Player.TELEBOT:
                pyxel.text(80, 20, "テレボット/TELEBOT", pyxel.COLOR_BLACK, self.app.jp_font)
            elif self.app.button == Player.TENKUZA_FURAKU:
                pyxel.text(80, 20, "天空座浮楽/FURAKU", pyxel.COLOR_BLACK, self.app.jp_font)
            # プレイヤー説明
            pyxel.rect(50, 45, pyxel.width - 60, 80, pyxel.COLOR_CYAN)
            
            # プレイヤーアート
            pyxel.rect(8, 12, 68, 68, pyxel.COLOR_BROWN)
            pyxel.rect(10, 14, 64, 64, pyxel.COLOR_LIGHT_BLUE)
            pyxel.text(30, 41, "Coming", pyxel.COLOR_WHITE)
            pyxel.text(34, 48, "soon", pyxel.COLOR_WHITE)

            # 各キャラクターの説明
            if self.app.button == Player.FLOATY:
                pyxel.text(81, 50, "プロパティ：なし", pyxel.COLOR_BLACK, self.app.jp_font)
                pyxel.text(80, 50, "プロパティ：なし", pyxel.COLOR_YELLOW, self.app.jp_font)
                pyxel.text(81, 64, "トリック：シールドキック", pyxel.COLOR_BLACK, self.app.jp_font)
                pyxel.text(80, 64, "トリック：シールドキック", pyxel.COLOR_LIME, self.app.jp_font)
                pyxel.text(80, 76, "ホバーを立ててシールドを作", pyxel.COLOR_LIME, self.app.jp_font)
                pyxel.text(80, 88, "り、方向転換する(シールドは", pyxel.COLOR_LIME, self.app.jp_font)
                pyxel.text(80, 100, "最大2つまで)。[CT5秒]", pyxel.COLOR_LIME, self.app.jp_font)
                pyxel.blt(10, 14, self.img0, 0, 0, self.img0.width, self.img0.height)
            elif self.app.button == Player.MR_SHADOW:
                pyxel.text(81, 50, "プロパティ：なし", pyxel.COLOR_BLACK, self.app.jp_font)
                pyxel.text(80, 50, "プロパティ：なし", pyxel.COLOR_YELLOW, self.app.jp_font)
                pyxel.text(81, 64, "トリック：影隠し", pyxel.COLOR_BLACK, self.app.jp_font)
                pyxel.text(80, 64, "トリック：影隠し", pyxel.COLOR_LIME, self.app.jp_font)
                pyxel.text(80, 76, "3秒間影に隠れて異空間に転移", pyxel.COLOR_LIME, self.app.jp_font)
                pyxel.text(80, 88, "する。見えない敵を一方的に", pyxel.COLOR_LIME, self.app.jp_font)
                pyxel.text(80, 100, "キルできる。[CT15秒]", pyxel.COLOR_LIME, self.app.jp_font)
            elif self.app.button == Player.TELEBOT:
                pyxel.text(81, 50, "プロパティ：なし", pyxel.COLOR_BLACK, self.app.jp_font)
                pyxel.text(80, 50, "プロパティ：なし", pyxel.COLOR_YELLOW, self.app.jp_font)
                pyxel.text(81, 64, "トリック：レーダーヒット", pyxel.COLOR_BLACK, self.app.jp_font)
                pyxel.text(80, 64, "トリック：レーダーヒット", pyxel.COLOR_LIME, self.app.jp_font)
                pyxel.text(80, 76, "画面上のランダムな位置に", pyxel.COLOR_LIME, self.app.jp_font)
                pyxel.text(80, 88, "テレポートする。稀に向き", pyxel.COLOR_LIME, self.app.jp_font)
                pyxel.text(80, 100, "が変わる。[CT10秒]", pyxel.COLOR_LIME, self.app.jp_font)
            elif self.app.button == Player.TENKUZA_FURAKU:
                pyxel.text(81, 50, "プロパティ：浮遊之舞", pyxel.COLOR_BLACK, self.app.jp_font)
                pyxel.text(80, 50, "プロパティ：浮遊之舞", pyxel.COLOR_YELLOW, self.app.jp_font)
                pyxel.text(80, 62, "落下時、画面中央上に戻る。", pyxel.COLOR_YELLOW, self.app.jp_font)
                pyxel.text(81, 76, "トリック：烈火之魂", pyxel.COLOR_BLACK, self.app.jp_font)
                pyxel.text(80, 76, "トリック：烈火之魂", pyxel.COLOR_LIME, self.app.jp_font)
                pyxel.text(80, 88, "勝負モードに入る。見えない", pyxel.COLOR_LIME, self.app.jp_font)
                pyxel.text(80, 100, "敵を1体キルすると、無敵", pyxel.COLOR_LIME, self.app.jp_font)
                pyxel.text(80, 112, "状態になる。[CT7秒]", pyxel.COLOR_LIME, self.app.jp_font)
            pyxel.text(pyxel.width - 36, 13, "PLAYER", pyxel.COLOR_YELLOW)
        elif self.app.button >= 4:
            # エネミー表示
            pyxel.rect(10, pyxel.height - 14 - 30, 30, 30, pyxel.COLOR_PURPLE)
            if self.app.button == 4:
                if (pyxel.frame_count // 5) % 3 == 0:
                    pyxel.blt(17, pyxel.height - 14 - 30 + 7, 0, 144, 0, 16, 16, pyxel.COLOR_PINK)
                elif (pyxel.frame_count // 5) % 3 == 1:
                    pyxel.blt(17, pyxel.height - 14 - 30 + 7, 0, 144, 16, 16, 16, pyxel.COLOR_PINK)
                elif (pyxel.frame_count // 5) % 3 == 2:
                    pyxel.blt(17, pyxel.height - 14 - 30 + 7, 0, 144, 32, 16, 16, pyxel.COLOR_PINK)
            elif self.app.button == 5:
                if (pyxel.frame_count // 5) % 3 == 0:
                    pyxel.blt(17, pyxel.height - 14 - 30 + 7, 0, 176, 0, 16, 16, pyxel.COLOR_BLACK)
                elif (pyxel.frame_count // 5) % 3 == 1:
                    pyxel.blt(17, pyxel.height - 14 - 30 + 7, 0, 176, 16, 16, 16, pyxel.COLOR_BLACK)
                elif (pyxel.frame_count // 5) % 3 == 2:
                    pyxel.blt(17, pyxel.height - 14 - 30 + 7, 0, 176, 32, 16, 16, pyxel.COLOR_BLACK)
            # エネミー名
            pyxel.rect(10, 10, pyxel.width - 20, 30, pyxel.COLOR_PURPLE)
            if self.app.button == 4:
                pyxel.text(20, 20, "グラビティ/GRAVITY", pyxel.COLOR_WHITE, self.app.jp_font)
            elif self.app.button == 5:
                pyxel.text(20, 20, "イーグル3世/EAGLE III", pyxel.COLOR_WHITE, self.app.jp_font)
                
            # 各エネミーの説明
            pyxel.rect(50, 45, pyxel.width - 60, 80, pyxel.COLOR_PURPLE)
            if self.app.button == 4:
                pyxel.text(61, 50, "プロパティ：トリックロック", pyxel.COLOR_BLACK, self.app.jp_font)
                pyxel.text(60, 50, "プロパティ：トリックロック", pyxel.COLOR_RED, self.app.jp_font)
                pyxel.text(60, 62, "プレイヤーに当たると、トリック", pyxel.COLOR_WHITE, self.app.jp_font)
                pyxel.text(60, 74, "のCTをリセットさせる。", pyxel.COLOR_WHITE, self.app.jp_font)
                pyxel.text(61, 88, "トリック：タフバレット", pyxel.COLOR_BLACK, self.app.jp_font)
                pyxel.text(60, 88, "トリック：タフバレット", pyxel.COLOR_RED, self.app.jp_font)
                pyxel.text(60, 100, "プレイヤーを追跡して弾を放つ。", pyxel.COLOR_WHITE, self.app.jp_font)
                pyxel.text(60, 112, "当たるとコインを-5する(コインが", pyxel.COLOR_WHITE, self.app.jp_font)
                pyxel.text(60, 124, "5未満の場合、ゲームオーバーとなる)。", pyxel.COLOR_WHITE, self.app.jp_font)
            elif self.app.button == 5:
                pyxel.text(61, 50, "プロパティ：なし", pyxel.COLOR_BLACK, self.app.jp_font)
                pyxel.text(60, 50, "プロパティ：なし", pyxel.COLOR_RED, self.app.jp_font)
                pyxel.text(61, 64, "トリック：ストライプショット", pyxel.COLOR_BLACK, self.app.jp_font)
                pyxel.text(60, 64, "トリック：ストライプショット", pyxel.COLOR_RED, self.app.jp_font)
                pyxel.text(60, 76, "プレイヤーを弾を放つ瞬間、上下に", pyxel.COLOR_WHITE, self.app.jp_font)
                pyxel.text(60, 88, "弾を放つ。当たるとレベルを-1し、", pyxel.COLOR_WHITE, self.app.jp_font)
                pyxel.text(60, 100, "コインを0にする(レベルが1の場合", pyxel.COLOR_WHITE, self.app.jp_font)
                pyxel.text(60, 112, "ゲームオーバーとなる)。", pyxel.COLOR_WHITE, self.app.jp_font)
            pyxel.text(pyxel.width - 32, 13, "ENEMY", pyxel.COLOR_WHITE)
        
        # 操作説明の表示
        pyxel.blt(pyxel.width - 25, pyxel.height // 2 - 16, 1, 0, 16, 20, 32, pyxel.COLOR_BLACK)
        if pyxel.btn(pyxel.KEY_W):
            pyxel.blt(pyxel.width - 25, pyxel.height // 2 - 16, 1, 0, 48, 8, 8, pyxel.COLOR_BLACK)
        if pyxel.btn(pyxel.KEY_S):
            pyxel.blt(pyxel.width - 25, pyxel.height // 2 - 16 + 24, 1, 0, 56, 8, 8, pyxel.COLOR_BLACK)