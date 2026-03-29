"""
Poly Briefing - Polymarket 早报推送
抓取 Polymarket 热门市场 + BTC 价格，推送到 Telegram
"""
import httpx
import asyncio
import json
from datetime import datetime

# ===== 配置 =====
TELEGRAM_BOT_TOKEN = "8116935713:AAGsE8NUkkO7uTzTUNxgWixUP57JgSZQ8e4"
TELEGRAM_CHAT_ID = "5074746294"
POLYMARKET_API = "https://clob.polymarket.com/markets?limit=10&closed=false"
BTC_API = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd,cny&include_24hr_change=true"

def load_secrets():
    try:
        with open("secrets.json") as f:
            return json.load(f)
    except Exception:
        return {}

async def get_btc_price():
    try:
        async with httpx.AsyncClient(timeout=10) as client:
            resp = await client.get(BTC_API)
            data = resp.json()
            usd = data["bitcoin"]["usd"]
            cny = data["bitcoin"]["usd"] * 7.26
            change = data["bitcoin"]["usd_24h_change"]
            return usd, cny, change
    except Exception as e:
        return None, None, f"获取失败: {e}"

async def get_polymarket_markets():
    try:
        async with httpx.AsyncClient(timeout=15) as client:
            resp = await client.get(POLYMARKET_API)
            data = resp.json()
            items = data.get("items", [])[:8]
            lines = []
            for m in items:
                question = m.get("question", "N/A")
                outcome = m.get("outcomes", ["?", "?"])
                prices = m.get("outcomePrices", ["?", "?"])
                vol = m.get("volume", 0)
                try:
                    vol_str = f"${float(vol)/1000:.1f}K"
                except:
                    vol_str = "N/A"
                lines.append(f"• {question}\n  {' / '.join(outcome)} → {', '.join(prices)} [{vol_str}]")
            return lines
    except Exception as e:
        return [f"获取失败: {e}"]

def send_telegram(message):
    import urllib.request
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    data = json.dumps({"chat_id": TELEGRAM_CHAT_ID, "text": message, "parse_mode": "HTML"}).encode()
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=10) as r:
        return json.loads(r.read())

async def main():
    time_str = datetime.now().strftime("%m-%d %H:%M")
    btc_usd, btc_cny, btc_chg = await get_btc_price()
    markets = await get_polymarket_markets()

    btc_info = ""
    if btc_usd:
        emoji = "📈" if btc_chg >= 0 else "📉"
        btc_info = f"{emoji} <b>BTC</b> ${btc_usd:,.0f} / ¥{btc_cny:,.0f}（24h {btc_chg:+.2f}%）"
    else:
        btc_info = "⚠️ BTC 价格获取失败"

    msg = f"""🌤 <b>Poly Briefing · {time_str}</b>
━━━━━━━━━━━━━━━━━━
{btc_info}

🏛 <b>Polymarket 热门</b>"""

    if markets:
        msg += "\n" + "\n".join(markets[:8])
    else:
        msg += "\n暂无数据"

    msg += "\n━━━━━━━━━━━━━━━━━━\n<tg-spoiler>🤖 OpenClaw Auto-Briefing</tg-spoiler>"

    try:
        result = send_telegram(msg)
        print(f"✅ 发送成功: {result.get('result', {}).get('message_id', '?')}")
    except Exception as e:
        print(f"❌ 发送失败: {e}")

if __name__ == "__main__":
    asyncio.run(main())
