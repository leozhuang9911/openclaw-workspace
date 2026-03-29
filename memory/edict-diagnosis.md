# Edict Windows 安装诊断报告

## 核心问题
容器内 `sync_officials_stats.py` 脚本读取路径：
- `~/.openclaw/agents/` → 容器内 Linux 路径 (`/root/.openclaw/`)
- 但实际数据在 Windows 主机：`C:\Users\PC\.openclaw\`

## 解决方案
Docker 卷挂载语法（Windows → Linux 容器）：
```
-v C:\Users\PC\.openclaw:/root/.openclaw
```

## 当前状态
- 容器运行：✅ (d7215d34c81d)
- 端口映射：✅ (7891:7891)
- 卷挂载：❌ (缺失)
- 看板数据：❌ (Demo 预设)

## 下一步
1. 删除旧容器
2. 启动新容器带卷挂载
3. 验证数据同步
