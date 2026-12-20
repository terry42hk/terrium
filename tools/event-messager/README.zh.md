# Event Messager

[English](README.md) | 繁體中文

一個替 AI agent 工作「完成就響鈴」的小工具。agent 做完、卡住或失敗時，執行一個指令，一則簡短通知就會經由你自己的 webhook 送到你的聊天程式或手機。

## 有甚麼用

你把工作交給 AI agent，然後離開。之後卻要不停回頭看：做完了沒有？卡住了？還是死了？

- 工作結束時 agent 會主動通知你：`done`、`needs-human`、`blocked` 或 `failed`。
- 如果工作過了限期仍未響鈴，你會收到一則 `no-reply` 通知。
- 只有一個 Python 3 檔案，只用標準庫。沒有常駐程式，沒有排程，只在被呼叫時才執行。
- 預設是 dry run（只試不發）。真正發送需要 `--send`，**並且**要有載有 webhook URL 和 token 的 env 檔。
- 通知只有四個欄位：`job`、`status`、`time`、`machine`。不含摘要、路徑或名字。

## 安裝

你只需要貼一段文字，等 agent 問你時再俾 webhook URL 同 token。

```text
Install Event Messager from https://github.com/terry42hk/terrium/tree/master/tools/event-messager

Download only the tools/event-messager folder into ~/.local/share/event-messager. Do not put it in iCloud or Dropbox. Make bin/ring, bin/dispatch and bin/overdue executable if they are not.

Create ~/.local/state/event-messager, copy example.env there as .env, and chmod 600 that file. Do not invent a webhook URL or token.

Run: sh ~/.local/share/event-messager/tests/dry-run.sh

Then ask me for my webhook URL and token. When I give them, write them into ~/.local/state/event-messager/.env, run python3 ~/.local/share/event-messager/notify.py config-check, and tell me only yes or no. Do not print the secrets. Do not send anything for real.
```

這段保留英文，方便直接貼上。意思是：只下載 `tools/event-messager`，放到 `~/.local/share/event-messager`，不要放進 iCloud 或 Dropbox；建好資料目錄和 `.env`；跑不連網測試；然後才問你要 webhook URL 和 token，寫入後只回報檢查結果是 yes 或 no，不要印出密鑰，也不要真正發送。任何能執行 shell 指令的 agent 都可以，例如 Claude Code、Codex 或 Antigravity。它不是 npm 套件，沒有 `npx` 安裝方式。

### 或者自己安裝

```sh
git clone --depth 1 --filter=blob:none --sparse https://github.com/terry42hk/terrium.git && cd terrium && git sparse-checkout set tools/event-messager && mkdir -p ~/.local/share ~/.local/state/event-messager && rm -rf ~/.local/share/event-messager && cp -R tools/event-messager ~/.local/share/event-messager && cp ~/.local/share/event-messager/example.env ~/.local/state/event-messager/.env && chmod 600 ~/.local/state/event-messager/.env && chmod +x ~/.local/share/event-messager/bin/ring ~/.local/share/event-messager/bin/dispatch ~/.local/share/event-messager/bin/overdue && sh ~/.local/share/event-messager/tests/dry-run.sh
```

然後把 webhook URL（必須是 `https://`）和 token 寫進 `~/.local/state/event-messager/.env`，再用 `python3 ~/.local/share/event-messager/notify.py config-check` 檢查。檢查只印 yes / no，不會印出密鑰。切勿 commit 這個 env 檔。

## 怎樣用

### 1. 派工作之前

```sh
bin/dispatch <job> <minutes>
```
記下這份工作和它的限期，並印出結果檔的路徑，讓你寫進 brief。

### 2. agent 的最後一步（每份 brief 都要貼上）

> Last step: write your result to `<data folder>/results/<job>.md` (write `<job>.md.tmp`, then `mv` it). Line 1 must be exactly one of `STATUS: done`, `STATUS: needs-human`, `STATUS: blocked`, `STATUS: failed`, with nothing else on it. Then run `<install folder>/bin/ring --send <data folder>/results/<job>.md`. If ring fails, do not redo the job and do not edit the result file again (an edit counts as a new round); just say "ring failed".

這段保留英文，方便直接貼給 agent。意思是：先寫 `.tmp` 再 `mv` 成結果檔；第一行必須是四種 `STATUS:` 之一，同一行不可有其他字；然後執行 `ring --send`；如果 ring 失敗，不要重做工作，也不要再改結果檔（改了會當作新一輪），只要回覆 "ring failed"。`<data folder>` 即資料目錄，`<install folder>` 即工具資料夾。

任何能執行一個 shell 指令、又能上網的 CLI 或 GUI agent 都可以用。

### 3. 響鈴

```sh
bin/ring <資料目錄>/results/<job>.md          # dry run：只印出會發送的內容
bin/ring --send <資料目錄>/results/<job>.md   # 真正發送
```
看到 `SENT: {...}` 代表接收端回覆了 2xx。看到 `SEND FAILED` 代表通知已保留，稍後會重試；想立即重發：`python3 notify.py retry --send`。

### 4. 檢查沒有回音的工作

```sh
bin/overdue                   # 列出過了限期、仍無結果的工作
bin/overdue --notify --send   # 同時為每份逾期工作發一則 no-reply
```
`overdue` 只在你呼叫時才執行。每部機器只看得到自己派出的工作。

## 你的接收端

任何符合以下條件的 HTTPS webhook 都可以：

1. 接受 `POST`，並檢查 `Authorization: Bearer <token>`（不符就回 401）。
2. 接受 JSON，內有四個字串欄位：`job`、`status`、`time`、`machine`。`status` 也可能是 `bad-format`（結果檔第一行格式錯）或 `no-reply`。
3. 確實收妥通知後才回覆 2xx。重試後可能收到重複通知，當作無害即可。
4. 以純文字把欄位顯示給人看，絕不當作指令執行。

`examples/receiver_example.py` 是一個最簡單的接收端（只用標準庫），請放在 HTTPS 後面使用。

## 注意

- 這是試用版，只在 macOS 測試過。現狀下不能在 Windows 執行。
- env 檔載有真正可用的 token。請用一個只能發通知、而且可以隨時更換 token 的 webhook。

- 可選：`STATUS_NOTIFY_HOME` 可改資料目錄（預設 `~/.local/state/event-messager`）。`STATUS_NOTIFY_MACHINE` 是通知上顯示的機器短名。

## 授權

MIT，見 [LICENSE](LICENSE)。Terrium 其餘部分採用 CC-BY-SA 4.0；這個工具採用 MIT。
