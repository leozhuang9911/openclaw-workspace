# Edict 模型配置检查与修复 - 2026-03-19 03:57

## 执行步骤
1. 检查 officials_stats.json 中的模型配置
2. 检查 openclaw.json 中的 Agent 模型配置
3. 如模型不是 ollama，更新配置
4. 重启 Gateway
5. 重新运行 sync_officials_stats.py
6. Telegram 汇报进度

## Telegram 配置
- Bot Token: 8116935713:AAH8jjcTcq_K5X5ApENf8As6ENT47EF_x0
- Chat ID: 5074746294

## 看板地址
http://127.0.0.1:7891

## 预期结果
- 12 个 Agent 模型：ollama/qwen3.5:cloud
- 旨意：0 道
- Gateway: 🟢 已启动
