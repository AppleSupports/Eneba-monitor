import os
import requests
import time
import json

# ================= CONFIGURATION =================
# 把你的 Cookie 填在这里
COOKIE_STR = "_ga_DLP0VZCBXJ=GS2.1.s1795768440$o2$g1$t1795768556$j15$l0$h0$dAlJn6P0L1-8XT72UsJhrVm2jDRWfgm6ghg; userId=846678393166441073193436653431663; exchange=NGN; region=global; scm=d.global.85ba23820d82e22d.9e1d98173cdd414cff9ed5128e77a8b87ca3a5f0bee7d47e278a4a81e43765e3; _gcl_au=1.1.338583587.1795850829; _ga=GA1.1.326669519.1795850828; auth=%7B%22accessToken%22%3A%22eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9.eyJhdWQiOiI4NzViN2NhMi02MDIyLTExZTgtYWZhYy0wMjQyYWMxNTAwMGEiLCJqdGkiOiIyZTBmYmMzMC1lYTBjLTExZjEtOWIxMS1jNmVlZmM5YWI5MGEiLCJpYXQiOjE3OTU3NDczNDYsIm5iZiI6MTc5NTc0NzM0Niwic3ViIjoiMGIxMzUzNmMtYmVhNi0xMWVkLTk0MzUtOTY0Y2VjYTNmNzBjIiwic2NvcGUiOiJ1c2VyIiwicHJlZmVycmVkX3VzZXJuYW1lIjoiYW50aG9ueXN0ZXZlbml2YW5AZ21haWwuY29tIiwiZW1haWwiOiJhbnRob255c3RldmVuaXZhbkBnbWFpbC5jb20iLCJyb2xlcyI6WyJST0xFX0VNQUlMX1ZFUklGSUVEIiwiUk9MRV9QSE9ORV9WRVJJRklFRCIsIlJPTEVfVVNFUiJdLCJwZXJtaXNzaW9ucyI6IiIsImVuYWJsZWQiOjEsImJhbm5lZCI6MCwiZnJvemVuIjowLCJwaG9uZV9udW1iZXIiOiI3ODY1NzAzMzcwIiwicGhvbmVfbnVtYmVyX3ByZWZpeCI6IisxIiwiZXhwIjoxNzk1ODMzNzQ1fQ.OPp9Y827TCIpkiuWA7mlLJ0KhjhGWCHZMx32HtqiXKYY42Mmeba_yxfveFUw9tSh-8_RBtwcO4mu5J4O6LhjB6jPC_cq8jLUqRzPOKHZGWqgvMyGDoYOr5Q7AArf8dN4SdBicjH-XNf7ueuO0-tKcyeAdPgGwGv3hfN_zQ70DdB5ITq1LTUVuFVVTtp3zxusNkRurRYyzU5R0FB44V_qlUJ6D18aER9mjjNP5-h8i1nedJebL1_QAdFIV-BWMbw1lbKlWxQSNi3EWYOD4A-Rdb9DVqUDmmnxOje7PCkYqnfb9QN8tyiEZchy-h8lN_kHRkStqzDvAPhuX5-xQwSm627ayErMPlHvRwOe0fsyTH1f9gokMaltBf8BBSMNKL4uzj6O0unUNOZ3cC-CLpMad-gRYjDFkXKc864VuU5WsvRkY_l_Vp2s97L_y_Tgi2z7jwGq9ysQBTObod1FeBY-b8F_Gxy3ePkj4TiTT3LsqeTKUDthJzym7bDlyQfT7y4uT706_rL2ldvbXuj6ruOW-DMM06iULBa2jSuKXYGMSNQtMEnJiyzwaE1fGaqhDSxdyimBHmm9vTuALpiz6xtILyihJcT2xCGduUM5mAmq5iFIyQR5o52-F9U9kfXHpABbGxZN2IYOVgDH2c1ZCxnQul8QWq1vRi4u0EwlBOsHl2I%22%2C%22refreshToken%22%3A%22def50200ac49e911347629cfa2702dcc3ff8249e54e56a8b9cb93cb0d5a9bfe244ddc382a8da11008510ca73ef0a336d720309c410730386f3cfe1a237fb92864b7d4ce6deaa850c589cb3d533575ff70c9ae4a9d5494d3fd22d55c8edae4ca06545c64d335d4a0e11304d8a0686fefc759d0a3acfc4a0274c5d4e2a0bf9867672936714d8e2075ab026f3449c68b94e0d9188cdaff0e181670ffb1df0f6079c8b0bf46e0ed5e181337f880bef0f741b86396ba27b50b4c3404ceb812a531ed7807f5d5f395b37aa516b0df8a86d6275c960c2422ba54f441ae810db62297f337fe2ada40b4bf056e1aef33e6d6e5d5fc11c626887993cc06f1fb78df638c3fab1e8a6ca5058e5bc113b7d01c71fabc3037884f612880c3aaef559ec4876a2dc9b18761ac16fb1d7682bed096e42692ecf81449b656181f0037cba3cfc51049c322db8b82f00a25a8eebd67b515c7c1e58%22%7D; lng=us; pw_login_notice=true; forterToken=1309a13d962240a6a901904ff71f461e_1795851729188_43_dUALT5b_32ck"

BOT_TOKEN = "9157050536:AAHbKXlOL7gFPQjRTJ5hZPOa5-D6O6-npos"
CHAT_ID = "-5511830684"

HEADERS = {
    "accept": "*/*",
    "accept-language": "en_US",
    "content-type": "application/json",
    "origin": "https://my.eneba.com",
    "user-agent": "Mozilla/5.0 (Linux; Android 16; Pixel 10) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Mobile Safari/537.36",
    "x-version": "20261126-142818",
    "Cookie": COOKIE_STR
}

API_URL = "https://graphql.eneba.com/graphql/"

# 1. 用于获取最新订单列表的 Payload
ORDERS_PAYLOAD = {
    "operationName": "OrdersPage",
    "variables": {"context": {"country": "US", "region": "global", "language": "en_US"}, "first": 15},
    "extensions": {"persistedQuery": {"version": 1, "sha256Hash": "e2d32319527f0be41f0e1270a6d7b8643c08655eb72fb2ec2ea839d76e1193d0_56019e9cb9737b4076d7dbe904bf96818f8a45044924fb6f6d92a2ab808ae572b3e79465792b11648244ae19182cc918c42959c8026091e04883ae88fa1c6005"}}
}

# 2. 你刚刚发我的 OrderPage Payload（用于获取 Token）
DETAILS_PAYLOAD_BASE = {
    "operationName": "OrderPage",
    "extensions": {
        "persistedQuery": {
            "version": 1,
            "sha256Hash": "340e03493c002cc0a4d5829998c1ec65e8019a7a2955ae53de2dd41534f10b52_303e217cab85ed8d4721155709bb43a23aefeafcb37d2e47aaa1f36c86ea72be158bbbd13cbf59fe0a3b4b432226173364cc368adf20c4d6d6e5c53620f9c306"
        }
    }
}

# 注意：你要把这里改成你截图里最新的那个订单号，不然可能会误报第一个单
LAST_ORDER_ID = "o-bb4ycwe" 

def send_telegram_alert(text):
    try:
        requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage", json={"chat_id": CHAT_ID, "text": text}, timeout=5)
    except Exception as e:
        print(f"TG Error: {e}")

def fetch_order_details(order_id):
    # 复制你的 Payload 基础结构，并填入当前的最新订单号
    payload = dict(DETAILS_PAYLOAD_BASE)
    payload["variables"] = {
        "context": {"country": "US", "region": "global", "language": "en_US"},
        "orderNumber": order_id,
        "userContext": {"country": "US", "region": "global", "language": "en_US"}
    }
    
    try:
        r = requests.post(API_URL, headers=HEADERS, json=payload, timeout=10)
        if r.status_code == 200:
            data = r.json()
            if "data" in data and data["data"].get("order"):
                return data["data"]["order"]
    except Exception as e:
        print(f"Error fetching details: {e}")
    return None

def check_orders():
    global LAST_ORDER_ID
    try:
        r = requests.post(API_URL, headers=HEADERS, json=ORDERS_PAYLOAD, timeout=10)
        if r.status_code == 200:
            data = r.json()
            try:
                edges = data["data"]["orders"]["edges"]
                if not edges: return
                
                latest = edges[0]["node"]
                current_id = latest["formattedNumber"]
                
                # 发现新订单
                if current_id != LAST_ORDER_ID:
                    LAST_ORDER_ID = current_id
                    item = latest["items"][0]["name"]
                    print(f"[{time.strftime('%H:%M:%S')}] New order found: {current_id}")
                    
                    # 去请求详情拿 Token
                    order_detail = fetch_order_details(current_id)
                    entry_token = None
                    secret = None
                    
                    if order_detail:
                        entry_token = order_detail.get("entryToken")
                        units = order_detail.get("units", [])
                        if units:
                            secret = units[0].get("secret")
                    
                    if entry_token:
                        msg = f"🚨 Daddy, new order!\nItem: {item}\nOrder ID: {current_id}\n\n🔑 EntryToken: {entry_token}\nSecret: {secret}\n\nGo to the App and view the key NOW!"
                    else:
                        msg = f"🚨 Daddy, new order!\nItem: {item}\nOrder ID: {current_id}\nFailed to get token. Check dashboard!"
                    
                    send_telegram_alert(msg)
                    print(msg)
            except KeyError as e:
                print(f"Parsing error: {e} - Data: {data}")
    except Exception as e:
        print(f"Conn Error: {e}")

if __name__ == "__main__":
    print("Starting monitor...")
    start_time = time.time()
    # 每次触发运行 4 分钟，每 15 秒查一次
    while time.time() - start_time < 240:
        check_orders()
        time.sleep(15)