# MARDEK RPG 繁體中文翻譯版

**[立即線上遊玩《MARDEK RPG》繁體中文版](https://catchtest.github.io/MARDEK-RPG-zh-TW/)**

[《MARDEK RPG》遊戲資料站](https://catchtest.github.io/MardekArchive/?lang=zh-Hant)收錄三章攻略、地圖，以及怪物、裝備與技能圖鑑。

**MARDEK-RPG-zh-TW** 是《MARDEK RPG》第一至第三章的非官方繁體中文翻譯版，原作由 Pseudolonewolf 開發。本專案以 Kongregate 上可免費遊玩的 Flash 版本為基礎。

- [第一章　墜落之星](https://www.kongregate.com/en/games/pseudolonewolf/mardek-rpg-chapter-1)
- [第二章　新英雄](https://www.kongregate.com/en/games/pseudolonewolf/mardek-rpg-chapter-2)
- [第三章　四方基石](https://www.kongregate.com/en/games/pseudolonewolf/mardek-rpg-chapter-3)

本專案以離線機器翻譯產生初稿，再使用 [OpenAI Codex](https://openai.com/codex/) 與 [GPT‑6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) 協助翻譯與校對，逐章比對角色對白、技能說明和道具名稱，統一三章的用語。

為了更符合現代玩家的遊玩習慣，繁體中文版在原版的遊戲設定中新增了「**加速移動**」選項。開啟後，角色在城鎮、迷宮和世界地圖上的移動速度加倍，戰鬥、對話和劇情演出則維持原速。

## 在 Windows 上執行

需要已安裝 [Python 3](https://www.python.org/downloads/windows/) 的電腦，並能在命令提示字元執行 `python`。遊戲已內附 [Ruffle](https://ruffle.rs/) 播放器，可在本機離線遊玩。

1. 將 `開始遊戲.cmd`、`serve.py`、`index.html`、`guide.html` 和 `player`、`zh-TW` 兩個資料夾放在同一目錄，按兩下 `開始遊戲.cmd`。
2. 預設瀏覽器開啟後，在頁面上方選擇章節。若未自動開啟，請前往 [本機遊戲頁面](http://127.0.0.1:18473/)。
3. 點一下遊戲畫面即可用鍵盤操作。遊玩期間請保持命令視窗開啟。
4. 離開前先到存檔水晶存檔，再關閉遊戲分頁和命令視窗。

進度保存在瀏覽器的本機網站資料中。下次遊玩請使用相同的瀏覽器、使用者設定檔和網址。

## 基本操作

| 按鍵 | 功能 |
| --- | --- |
| 方向鍵 | 移動或選擇 |
| X | 確定或互動 |
| Z | 取消或加快對話 |
| Enter | 開啟選單 |
| L | 查看對話紀錄 |
