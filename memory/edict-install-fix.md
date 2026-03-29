# Edict Windows 安装 - 正确配置步骤

## 官方教程（Windows 适配）
https://github.com/cft0808/edict/blob/main/docs/getting-started.md

## Windows Docker 卷挂载语法
```powershell
docker run -d --name edict -p 7891:7891 -v "$env:USERPROFILE\.openclaw:/root/.openclaw" cft0808/sansheng-demo:latest
```

## 关键点
- `-v` 参数挂载卷
- Windows 路径：`$env:USERPROFILE\.openclaw`
- 容器内路径：`/root/.openclaw`
- 脚本读取 `/root/.openclaw/agents/` 需要卷挂载才能访问 Windows 数据

## 执行命令
```powershell
# 停止删除旧容器
docker stop edict
docker rm edict

# 启动新容器带卷挂载
docker run -d --name edict -p 7891:7891 -v "$env:USERPROFILE\.openclaw:/root/.openclaw" cft0808/sansheng-demo:latest

# 等待启动
Start-Sleep -Seconds 10

# 验证
docker logs edict --tail 20
```

## 预期结果
- 看板显示真实 Agent 数据（12 个）
- 模型：ollama/qwen3.5:cloud
- 旨意：0 道（新安装）
