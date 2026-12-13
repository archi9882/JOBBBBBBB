# Claude Code 新手技巧指引（Vibe Coding 入門）

Dec 12, 2026 · @Archi Sung

## 先懂一個核心觀念：context 會滿

新手最該先記住的一件事：Claude Code 的對話內容（context）會很快被填滿，填得越滿，表現越差。Anthropic 的官方最佳實踐指出，大部分技巧都源自這個限制。

- **context** 就是 Claude 這次對話裡「看得到的全部內容」：你的訊息、它讀過的檔案、指令輸出、錯誤訊息。
- 對話拖很長之後，Claude 開始忘記早先的規則、重複犯同樣的錯，這通常是 context 太滿，不是你問錯了。
- 因此本指引的每個技巧，都在做三件事之一：**少放垃圾進去**、**讓 Claude 一次做對**、**不對就重開**。

## 技巧 1：給 Claude 一個能自己驗證的方法

最高效的單一習慣：每個任務都附上一個 Claude 能自己執行的檢查，例如測試、建置指令或截圖比對。官方說法是，這是「你得盯著看」和「你可以放手去做別的事」的差別。沒有檢查時，Claude 看起來做完了就會停手。

| 情境 | 不好的說法 | 好的說法 |
| --- | --- | --- |
| 寫功能 | 寫一個驗證 email 的函式 | 寫 validateEmail 函式。測試案例：user@example.com 應為 true，invalid 應為 false，user@.com 應為 false。實作完請執行測試 |
| 改畫面 | 把儀表板弄得好看一點 | \[貼上設計截圖\] 照這個設計實作。完成後截圖，和原圖比對，列出差異並修正 |
| 修錯誤 | 建置失敗了 | 建置出現這個錯誤：\[貼上錯誤訊息\]。請修正並確認建置成功。要找出根本原因，不要只是把錯誤壓掉 |

**為什麼有效：** 「好的說法」同時交代了三件事，也就是要什麼、怎麼算完成、不能走哪條捷徑。

**初學者提醒：** 看不懂程式碼沒關係，只要學會問「怎麼證明它是對的？」。讓 Claude 自己跑測試或截圖，比你肉眼檢查可靠。Claude 通過檢查之後，你再自己打開實際的網頁或程式確認一次。

## 技巧 2：先探索與計畫，再寫程式

讓 Claude 直接動手，常常得到「解決了錯誤問題」的程式。官方建議用 plan mode 把探索和執行分開。

**建議的四階段流程：**

1. 探索：進入 plan mode，Claude 只讀檔案、回答問題，不改任何東西。按 Shift+Tab 直到狀態列顯示 plan mode，或用 `claude --permission-mode plan` 啟動。
2. 計畫：請 Claude 寫出詳細的實作計畫，你讀過、修改後再同意。
3. 實作：切回一般模式，讓 Claude 照計畫寫，並對照計畫驗證。
4. 提交：請 Claude 寫清楚的 commit 訊息。

| 不好的說法 | 好的說法 |
| --- | --- |
| 幫我加登入功能 | （先進 plan mode）先讀現有程式，說明目前用戶資料怎麼存，再列出登入功能的實作計畫。先不要改任何檔案 |
| （計畫出來後直接說）好，開始 | 計畫第 3 步我要改：密碼不要自己實作加密，用現成的套件。修改後內容確認再開始 |

**什麼時候可以跳過：** 官方的判斷標準是，如果你能用一句話描述這次的改動（例如改錯字、改一個按鈕顏色），就不用計畫。改動涉及多個檔案，或你不熟程式碼時，就一定要先計畫。

**初學者提醒：** 看不懂計畫時，直接問 Claude「用白話解釋第 2 步為什麼這樣做」，這也是學程式最快的方式。

## 技巧 3：Prompt 寫法對照

把 Claude 當成「聰明但剛到職、不了解你專案的新同事」，你說得越精確，結果越好。以下每一列都是同一件事的「差」與「好」兩種說法。

| 原則 | 不好的說法 | 好的說法 |
| --- | --- | --- |
| 具體、有範圍 | 修好登入 | 用錯誤密碼登入時，頁面沒有任何提示。請在 login.js 顯示「密碼錯誤」，其他檔案不要動，並補一個測試 |
| 說原因 | 不要用 npm | 請用 bun，因為這個專案的鎖定檔是 bun.lockb，混用會造成版本衝突 |
| 說要做什麼，而非不要做什麼 | 回答時不要用條列式 | 請用流暢的段落文字回答 |
| 給範例 | 把日期統一格式 | 把日期統一成 YYYY-MM-DD。例如 12 Mar 2026 變 2026-03-12，3 Dec 2026 變 2026-12-03 |
| 用標籤分開內容 | 直接貼一大段錯誤加一句話 | 用 `<error>…</error>` 包住錯誤訊息，再在標籤外寫「請找出原因並修正」 |

**重點說明：**

- 官方建議範例放 3 到 5 個效果最好，而且要包含不同的情況。
- 用 XML 標籤把「指令」「資料」「錯誤訊息」分開，可以減少 Claude 誤解。標籤名稱要在整份 prompt 中保持一致。
- 開頭用「寫、分析、產生」這類動詞，直接說你要什麼，不用客套開場。
- 想要「完整」就明說「完整」。比起「做一個儀表板」，「做一個儀表板，包含盡可能多的相關功能與互動」會得到更豐富的結果。

## 技巧 4：用 CLAUDE.md 記住專案規則

CLAUDE.md 是 Claude 每次開始對話時自動讀取的檔案，適合放「每次都要重講」的事。第一次可以輸入 `/init`，讓 Claude 依照專案結構產生草稿，再慢慢修改。

**適合放的內容：** 常用指令（怎麼跑、怎麼測試）、重要檔案位置、程式風格、不能碰的東西。

| 不好的 CLAUDE.md | 好的 CLAUDE.md |
| --- | --- |
| 寫出漂亮、乾淨、高品質的程式碼 | 縮排用 2 個空格。檔名用小寫加連字號。 |
| 測試很重要，請多測試 | 改完程式後執行 `bun test`。優先只跑相關的單一測試，不要每次都跑全部。 |
| 不要亂改設定 | 不要修改 .env 與 package-lock.json，因為它們含有金鑰與鎖定版本。 |
| 把整份 API 文件用 @ 貼進來 | 只寫「API 文件在 docs/api.md，需要時再讀」 |

**為什麼好的版本有效：** 好的規則是可以被檢查的（有沒有 2 格縮排，一看就知道），而「高品質」沒有人知道怎麼算。另外，貼進整份文件會在每次對話開始就吃掉 context，違反第 1 節的原則。

**維護原則：**

- 只放 Claude 光看程式碼猜不到的事。能從程式碼看出來的，不用寫。
- 同一件事被你糾正第二次，就把它寫進 CLAUDE.md。
- 太長的 CLAUDE.md 會讓規則被稀釋。定期刪掉過時或矛盾的內容。
- 規則寫了仍被無視，且不能出錯的，改用下一節的 hook。

## 技巧 5：用 Hooks 強制執行不能出錯的規則

CLAUDE.md 是建議，Hook 是強制：它是 Claude Code 在特定時點自動執行的 shell 指令，不靠模型決定要不要做。設定位置是 `.claude/settings.json`（專案用，可提交到 git）或 `~/.claude/settings.json`（所有專案）。也可以直接請 Claude 幫你寫。

| 想要的效果 | 只靠 CLAUDE.md（會被忽略） | 用 Hook（一定執行） |
| --- | --- | --- |
| 不要改 .env | 寫「不要修改 .env」 | PreToolUse hook 在編輯前放行檢查，符合就擋掉 |
| 程式碼格式統一 | 寫「改完要跑 prettier」 | PostToolUse hook 每次改檔後自動跑 |
| 對話壓縮後忘記規則 | 希望它記得 | SessionStart hook 在壓縮後重新貼回規則 |
| 做完要通知我 | 盯著畫面 | Notification hook 彈出系統通知 |

### 範例 A：每次改檔後自動格式化

設定在 `.claude/settings.json`，需要先安裝 jq。官方測試方式：請 Claude 加一行單引號字串，再打開檔案確認已被改成雙引號。

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "f=$(jq -r '.tool_input.file_path') && npx prettier --write --ignore-unknown \"$f\""
          }
        ]
      }
    ]
  }
}
```

### 範例 B：擋掉對敏感檔案的修改

第 1 步，建立 `.claude/hooks/protect-files.sh`。退出碼 2 代表「阻止」，寫到 stderr 的文字會回傳給 Claude 當回饋：

```bash
#!/bin/bash
INPUT=$(cat)
FILE_PATH=$(echo "$INPUT" | jq -er '.tool_input.file_path // ""') || { echo "Blocked: can't read hook input" >&2; exit 2; }

for pattern in ".env" "package-lock.json" ".git/"; do
  if [[ "$FILE_PATH" == *"$pattern"* ]]; then
    echo "Blocked: $FILE_PATH matches protected pattern '$pattern'" >&2
    exit 2
  fi
done

exit 0
```

第 2 步，設為可執行：`chmod +x .claude/hooks/protect-files.sh`。

第 3 步，在 `.claude/settings.json` 註冊：

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "\"$CLAUDE_PROJECT_DIR\"/.claude/hooks/protect-files.sh"
          }
        ]
      }
    ]
  }
}
```

第 4 步，測試：請 Claude 在 .env 加一行註解，它應該被擋下來。注意，Claude 仍可透過 shell 指令修改檔案，要更嚴格請再加 `permissions.deny` 的 `Edit(/.env)` 規則，或設定 sandbox。

### 範例 C：壓縮後重新提醒規則

```json
{
  "hooks": {
    "SessionStart": [
      {
        "matcher": "compact",
        "hooks": [
          {
            "type": "command",
            "command": "echo 'Reminder: use Bun, not npm. Run bun test before committing.'"
          }
        ]
      }
    ]
  }
}
```

**初學者常踩的坑：**

- Hook 成功時畫面上不會顯示任何東西，要確認有沒有執行，輸入 `/hooks` 看有沒有註冊，或直接看檔案是否真的被改動。
- `/hooks` 選單是唯讀的，要改設定得編輯 JSON，或請 Claude 代為修改。
- Matcher 區分大小寫，`Edit|Write` 寫成 `edit|write` 就不會觸發。
- Hook 腳本沒有執行權限、或沒裝 jq，會失敗。
- 已經執行完的動作不能倒回，PostToolUse hook 無法復原。

## 技巧 6：管理 context，並用 git 當安全網

對話會變長，程式也會被改壞。這一節教你「重開」和「復原」。其中帶「社群做法」標記的是第三方整理的經驗，不是官方文件的明文。

| 情況 | 不好的做法 | 好的做法 |
| --- | --- | --- |
| 換了完全不同的任務 | 在同一個對話繼續做 | 任務之間輸入 `/clear`，重開一個乾淨的 context |
| Claude 一直出錯，你一直糾正 | 連續糾正三四次，對話越拖越長 | 糾正兩次就停，`/clear` 後把學到的教訓寫進新的 prompt |
| 長任務做到一半 context 快滿了 | 硬撐到自動壓縮、重要細節丟失 | 「文件化再清除」（社群做法）：先要 Claude 把計畫與進度寫到 PLAN.md，再 `/clear`，新對話一開始就讓它讀 PLAN.md |
| 想問一個小問題 | 在主對話裡讓 Claude 讀一堆檔案 | 用子代理（subagent）去查，只把結論帶回來 |

**用 git 當安全網（社群常見做法）：**

開始任務前先讓工作目錄保持乾淨，這樣之後能精準看到 Claude 改了什麼，也很容易退回。

1. 開始前：執行 `git status`，確認沒有未提交的改動，有的話先 commit。
2. 做完一個小步驟：執行 `git diff` 看改動，沒問題就請 Claude 寫 commit。
3. 發現改壞了：用 `git restore <檔案>` 退回單一檔案。這會丟棄還沒提交的改動，所以才要常 commit。

**一句話記憶：** 小步、常 commit、任務間常 `/clear`。

## 技巧 7：省 token，清掉過時的寫法

從舊模型延用下來的 prompt 習慣，在新模型上可能反而浪費 token。Anthropic 的文章指出，新模型會把這些指令從字面執行。以下每一列都是官方列出的反模式，對照改法。

| 反模式 | 不好的寫法 | 好的寫法 |
| --- | --- | --- |
| 驗證儀式 | 回答前請再三確認一次你的工作 | 完成後執行 `bun test`，全部通過才算完成 |
| 加強語氣 | CRITICAL：你必須絕對徹底地檢查所有檔案 | 只修改 login.js 的密碼錯誤提示，完成標準是測試通過 |
| 固定步驟模板 | 請依序：①分析 ②列出問題 ③再列一次問題 ④修正 | 目標：修正登入提示。限制：不動資料庫。完成標準：測試通過 |
| 過時的範例 | 沿用為舊模型缺點而寫的範例 | 改用目前需要的 3 到 5 個範例 |
| 矛盾的規則 | 「盡量簡短」同時寫「詳細說明每一步」 | 選一個：「先給結論，最多 5 句」 |
| 過時設定 | 沿用手動 thinking 預算的舊設定 | 移除它，改設定 effort，並確認新模型支援 |

**可直接執行的檢查：** 在 Claude Code 輸入 `/claude-api prompt-audit`，官方文章說它會檢查上述幾種反模式。

**Effort 不要一律最高：**

- 過高的 effort 會過度思考，增加成本和等待時間，甚至降低品質。
- 過低則可能資料還沒收集夠就收工。
- 簡單任務（改字、改色）用中低 effort，複雜任務（跨多檔的重構）再拉高。這是我依官方原則做的簡化建議，實際請以你自己的結果為準。
- 回答太長時，直接要求簡潔。官方文件提到 Opus 5 的預設回應較長，調整 effort 不能穩定改變長度。

## 技巧 8：讓 Claude 讀得少、讀得準

讀進 context 的每一個 token 都要付費，也會擠掉工作空間。原則是只讓 Claude 看到它需要的部分。官方成本文件提到，讓 Claude 讀一萬行的日誌找錯誤，不如先用 hook 篩出含 ERROR 的行，可以把幾萬 token 減到幾百。

| 情境 | 不好的做法 | 好的做法 |
| --- | --- | --- |
| 指定檔案 | 幫我看看專案哪裡有問題 | 用 `@src/auth/login.js` 帶入檔案：密碼錯誤時沒有提示，請在這個檔案修正 |
| 錯誤日誌 | 把整份 log 貼上去 | 先用 grep 只留 ERROR 與前後幾行，或用 `cat error.log \| claude -p "這是什麼問題"` |
| 大型資料檔 | 幫我看 50MB 的 sales.csv，哪個月營收最高 | 先寫腳本印出欄位、前 5 列與總列數，再寫腳本算結果，只印結果 |
| 探索大型程式 | 在主對話讓 Claude 讀完整個 orders 模組 | 用 subagent 讀完 orders 模組，只回傳一段摘要 |
| 不該讀的檔案 | 口頭叫 Claude 不要讀 .env | 在 settings.json 用 deny 規則：`Read(./.env)` |

### 先寫腳本再讀：三步驟

大檔案不要讓 Claude 整份讀進去，改讓它寫腳本讀，只把輸出帶回對話。這是官方 hook 預處理概念的延伸用法，文件沒有特別給它名稱。

1. **先看結構。** 只印欄位名稱、前 5 列、總列數。
2. **確認結構後再計算。** 用真實的欄位名稱寫計算腳本，避免 Claude 猜欄位。
3. **限制輸出長度。** 只印摘要或前 20 列。

```text
sales.csv 很大，不要整份讀。先寫一個 Python 腳本，只印出欄位名稱、前 5 列和總列數。
確認結構後，再寫腳本算出每個月的營收，只印結果表，不要印原始資料。
```

**適用：** CSV、Excel、JSON、很長的日誌、要先抽文字的 PDF、要統計很多檔案（例如數有幾個檔案含 TODO）。小檔案直接用 `@` 讀就好。

**注意：** 腳本在你的電腦上執行，涉及寫入或刪除時先看過再批准。deny 規則不涵蓋腳本自己開檔的情況。腳本可以重跑，結果比「Claude 讀完後口述」更容易驗證。

## 技巧 9：進階小技巧（官方最佳實踐補充）

這些不是第一天就要學，但遇到對應情境時很有用。部分功能依 Claude Code 版本或方案而異。

| 情境 | 不好的做法 | 好的做法 |
| --- | --- | --- |
| 還沒想清楚要什麼 | 直接說「做一個限流功能」 | 說「我想加 API 限流但還沒想清楚。訪談我，直到你能寫出規格，寫成 SPEC.md」，再開新對話照 SPEC.md 做 |
| 確認有沒有做完 | 在 CLAUDE.md 寫「結束前記得跑型別檢查」 | 用 Stop hook 強制跑型別檢查，失敗就把 Claude 送回去繼續 |
| 抓出自己寫的錯 | 「再檢查一次你寫的」 | 用 subagent 對照 SPEC.md 審查，只報告影響正確性的缺口，跳過風格 |
| 小問題 | 在主對話問，歷史越來越長 | 用 `/btw TypeScript Record 語法是什麼`，不進對話歷史 |
| 想要更完整的成果 | 做一個設定頁 | 依設計稿做設定頁。be ambitious：空狀態與錯誤狀態、儲存流程接好、鍵盤操作，不只是版面 |
| 某一題特別難 | 把整個對話的 effort 調到 max | 只在那一則訊息加 `ultrathink` |

### Stop hook：強制型別檢查通過才能結束

退出碼 2 會阻止結束，stderr 的內容會回傳給 Claude，所以要把編譯器輸出導到 stderr。連續阻擋 8 次且中間沒有工具呼叫時，Claude Code 會強制結束。

```json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          { "type": "command", "command": "pnpm tsc --noEmit 1>&2 || exit 2" }
        ]
      }
    ]
  }
}
```

### 唯讀審查者 subagent

存成 `.claude/agents/reviewer.md`。`tools` 只給讀取相關，它就無法修改任何檔案，這個限制由 Claude Code 強制執行。

```markdown
---
name: reviewer
description: Reviews changed files against the spec they were built from. Use after implementing a feature, before opening the PR.
tools: Read, Grep, Glob
---
You're reviewing code you didn't write. Compare the changed files against the spec you're given,
check that every requirement is implemented and the listed edge cases have tests,
and report only the gaps that affect correctness. Skip style.
```

### 其他快速技巧

- **長流程放進 skill，不要塞 CLAUDE.md。** skill 只在需要時才載入，有副作用的流程（如發版）可設成只能由你手動啟動。CLAUDE.md 建議保持在 200 行以內。
- **有 CLI 就不要用 MCP。** `gh`、`aws` 這類指令更省 context，不用的 MCP server 用 `/mcp` 關掉。
- **型別語言裝 code intelligence 外掛。** Claude 可直接跳到定義，不必先 grep 再讀好幾個檔案。
- **走歪了立刻處理。** `Esc` 立即停止，`/rewind`（或連按兩次 Esc）退回先前版本。糾正兩次還是錯，就 `/clear` 後重寫 prompt。只靠 Bash 指令改的檔案不會被還原，所以 git 仍要用。
- **整理 session。** `/rename` 取名後可用 `claude --resume 名稱` 接著做。`/compact` 可指定保留重點，例如 `/compact keep the API changes and the test commands`。
- **用 `/usage` 看建議。** 訂閱方案上會列出用量大宗並給建議，按 `f` 可讓 Claude 代為套用。`/doctor prompt-audit` 可檢查過時或互相矛盾的指令。
- **無人看管時加上限。** 用 `claude -p` 跑腳本時，加 `--max-turns` 或 `--max-budget-usd`，避免失控。

## 模型不遵守規則時的排查順序

規則沒被遵守，多半是寫法和 context 的問題，不是模型不聽話。由便宜到貴、由快到慢依序排查。

1. **先檢查規則有沒有互相矛盾。** 例如 CLAUDE.md 寫「每次都跑全部測試」，另一處又寫「只跑相關測試」。新模型會照字面執行，結果不可預測。
2. **改成正面說法。** 把「不要用 console.log」改成「除錯訊息請用 logger.debug()」。
3. **補上原因。** 「除錯訊息請用 logger.debug()，因為 console.log 不會寫進記錄檔，線上問題查不到」。
4. **拿掉強調語氣。** 把 CRITICAL、絕對、一定要 這類字拿掉，改成多一句交代原因。
5. **給一到三個例子。** 例如「logger.debug('user login failed', { userId })」這種寫法是對的。
6. **檢查 CLAUDE.md 是否太長。** 規則越多，每條被重視的程度越低。刪掉能從程式碼看出來的、過時的、重複的。
7. **`/clear` 後重測。** 新對話就遵守、舊對話不遵守，那就是 context 太滿，不是規則寫不好。
8. **不能出錯的規則，改用 hook 或權限規則。** 例如用 PreToolUse hook 擋下含有 console.log 的寫入，再把原因寫在阻擋訊息裡回饋給 Claude。

**要驗證「有沒有改善」：** 不要靠單一次印象。拿同樣的任務跑 3 到 5 次，看規則被遵守的比例，再決定改法有沒有用。官方也建議先定義成功標準，再用評估來測試。

## 新手速查表與第一週練習

遇到問題時先查這張表，再回到對應的章節。

| 症狀 | 先試這個 | 章節 |
| --- | --- | --- |
| Claude 做完了，但程式跑不起來 | 開頭就給測試、建置指令或截圖，讓它自己驗證 | 技巧 1 |
| 改動改了一堆不該改的檔案 | 先用 plan mode 看計畫，再限定範圍 | 技巧 2、技巧 3 |
| 每次都要重講同樣的規則 | 寫進 CLAUDE.md，用「可檢查」的寫法 | 技巧 4 |
| 規則一再被無視，且不能出錯 | 改用 hook 或權限規則強制 | 技巧 5 |
| 對話越到後面越笨 | `/clear` 重開，必要時先把進度寫成文件 | 技巧 6 |
| 改壞了不知道怎麼退 | 開始前 commit，用 git 退回 | 技巧 6 |
| 回答太長、花太多 token | 拿掉強調語氣和驗證儀式，直接要求簡潔 | 技巧 7 |
| 規則時對時不對 | 依排查順序逐項試，用 3 到 5 次重跑驗證 | 排查順序 |

### 第一週練習

- [ ] 第 1 天：輸入 `/init` 產生 CLAUDE.md，刪掉沒用的行，只留 3 到 5 條可檢查的規則。
- [ ] 第 2 天：用 plan mode 做一個小功能，讀計畫，改一個步驟再執行。
- [ ] 第 3 天：每個任務都附上「完成標準」，例如測試要通過。
- [ ] 第 4 天：請 Claude 幫你寫一個「擋住 .env」的 hook，用 `/hooks` 確認已註冊。
- [ ] 第 5 天：開始任務前先 commit，任務之間用 `/clear`。
- [ ] 第 6 天：回顧一次，把你糾正過兩次以上的事寫進 CLAUDE.md。
- [ ] 第 7 天：執行 `/claude-api prompt-audit`，清掉過時的寫法。

### Sources

- [Reducing cost and improving performance with Claude Platform](https://claude.com/blog/reducing-cost-and-improving-performance-with-claude-platform)
- [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices)
- [Automate actions with hooks](https://code.claude.com/docs/en/hooks-guide)
- [Prompting best practices](https://platform.claude.com/en/docs/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Claude Code best practices: planning, context transfer, TDD (DataCamp，社群文章)](https://www.datacamp.com/tutorial/claude-code-best-practices)
- [Claude Code CLI: best practices (DEV Community，社群文章)](https://dev.to/mikhkonkov/claude-code-cli-best-practices-431j)

本文中的 CLAUDE.md 、 hook 、 prompt 對照範例是依上述文件原則改寫。每個範例的具體內容（如 bun、login.js）是示意，請替換成你自己的專案。
