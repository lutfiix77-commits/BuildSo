import requests
import json
import time
import os
import sys
import random
import asyncio
import urllib.parse
from datetime import datetime
from telethon import TelegramClient, functions

R = '\033[91m'
G = '\033[92m'
Y = '\033[93m'
B = '\033[94m'
C = '\033[96m'
W = '\033[97m'
RESET = '\033[0m'

API_ID = 28752231
API_HASH = 'ec1c1f2c30e2f1855c3edee7e348480b'

os.system("clear")

def get_timestamp():
    return str(int(time.time() * 1000))

def get_current_time():
    return datetime.now().strftime("%H:%M:%S")

def clear_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')

async def loading_anim(text, duration=3):
    frames = ["▰▱▱▱▱", "▰▰▱▱▱", "▰▰▰▱▱", "▰▰▰▰▱", "▰▰▰▰▰", "▱▰▰▰▰", "▱▱▰▰▰", "▱▱▱▰▰", "▱▱▱▱▰"]
    end_time = time.time() + duration
    i = 0
    while time.time() < end_time:
        sys.stdout.write(f"\r{Y}{frames[i % len(frames)]} {text}...{RESET}")
        sys.stdout.flush()
        await asyncio.sleep(0.1)
        i += 1
    sys.stdout.write(f"\r{G}{' '*30}\n{RESET}")

USER_AGENTS = [
    "Mozilla/5.0 (Linux; Android 14; SM-S918B Build/UP1A.231005.007) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.6099.193 Mobile Safari/537.36 Telegram-Android/10.6.1",
    "Mozilla/5.0 (Linux; Android 13; SM-A546E Build/TP1A.220624.014) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.6045.163 Mobile Safari/537.36 Telegram-Android/10.2.0",
    "Mozilla/5.0 (Linux; Android 12; SM-G991B Build/SP1A.210812.016) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.5735.196 Mobile Safari/537.36 Telegram-Android/9.6.0",
    "Mozilla/5.0 (Linux; Android 11; Redmi Note 9 Pro Build/RKQ1.200826.002) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/111.0.5563.116 Mobile Safari/537.36 Telegram-Android/9.3.3",
    "Mozilla/5.0 (Linux; Android 13; Redmi Note 12 Pro Build/TKQ1.221114.001) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.6045.163 Mobile Safari/537.36 Telegram-Android/10.2.0",
    "Mozilla/5.0 (Linux; Android 14; POCO F5 Build/UKQ1.231003.002) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.6099.193 Mobile Safari/537.36 Telegram-Android/10.6.1",
    "Mozilla/5.0 (Linux; Android 13; CPH2457 Build/TP1A.220624.014) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.5993.111 Mobile Safari/537.36 Telegram-Android/10.1.0",
    "Mozilla/5.0 (Linux; Android 14; CPH2525 Build/UP1A.231005.007) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.6099.193 Mobile Safari/537.36 Telegram-Android/10.6.1",
    "Mozilla/5.0 (Linux; Android 13; V2230 Build/TKQ1.221114.001) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.6045.163 Mobile Safari/537.36 Telegram-Android/10.2.0",
    "Mozilla/5.0 (Linux; Android 12; V2149 Build/SP1A.210812.016) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.5735.196 Mobile Safari/537.36 Telegram-Android/9.6.0",
    "Mozilla/5.0 (Linux; Android 13; RMX3760 Build/TKQ1.221114.001) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.6045.163 Mobile Safari/537.36 Telegram-Android/10.2.0",
    "Mozilla/5.0 (Linux; Android 14; RMX3851 Build/UP1A.231005.007) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.6099.193 Mobile Safari/537.36 Telegram-Android/10.6.1",
    "Mozilla/5.0 (Linux; Android 12; Pixel 6 Pro Build/SQ3A.220705.004) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.5735.196 Mobile Safari/537.36 Telegram-Android/9.6.0",
    "Mozilla/5.0 (Linux; Android 14; Pixel 8 Build/UP1A.231005.007) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.6099.193 Mobile Safari/537.36 Telegram-Android/10.6.1",
    "Mozilla/5.0 (Linux; Android 12; ELE-L29 Build/HUAWEIELE-L29) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/111.0.5563.116 Mobile Safari/537.36 Telegram-Android/9.3.3",
    "Mozilla/5.0 (Linux; Android 13; LE2123 Build/RKQ1.211119.001) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.5993.111 Mobile Safari/537.36 Telegram-Android/10.1.0",
    "Mozilla/5.0 (iPhone; CPU iPhone OS 17_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1 Telegram-iOS/10.6",
    "Mozilla/5.0 (iPhone; CPU iPhone OS 16_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.0 Mobile/15E148 Safari/604.1 Telegram-iOS/10.3",
    "Mozilla/5.0 (Linux; Android 14; K Build/UP1A.231005.007) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.6099.193 Mobile Safari/537.36 Telegram-Android/10.6.1"
]

async def main():
    print(f"{C}============================================={RESET}")
    print(f"{G}🚀 Welcome To ATF Miner BY SYNDICATEBOT NET 🚀{RESET}")
    print(f"{C}============================================={RESET}")
    print(f"{W}Features:{RESET}")
    print(f"{Y}1. Single Account{RESET}")
    print(f"{Y}2. Multiple Account{RESET}")
    print(f"{C}============================================={RESET}")
    
    choice = input(f"{W}Choose Number to Run : {RESET}")
    
    if choice == "2":
        print(f"\n{R}⚠️ Sorry, this feature is not supported right now. Wait for admin to update the script for Multiple Accounts. ⚠️{RESET}")
        sys.exit()
    elif choice == "1":
        await loading_anim("Scanning Session", 2)
        
        session_name = "atf_miner"
        client = TelegramClient(session_name, API_ID, API_HASH)
        
        await client.connect()
        
        if not await client.is_user_authorized():
            phone_number = input(f"{W}Enter Your Telegram Number => {RESET}")
            await client.send_code_request(phone_number)
            otp_code = input(f"{W}Enter Telegram OTP => {RESET}")
            await client.sign_in(phone_number, otp_code)
            
        clear_terminal()
        print(f"{C}========================================{RESET}")
        print(f"{G}⛏️  ATF MINER AUTO MINING & BOOST ⛏️{RESET}")
        print(f"{C}========================================{RESET}")
        print(f"{W}Created By : {Y}SYNDICATEBOT NET{RESET}")
        print(f"{C}=============== {W}{get_current_time()}{W} ==============={RESET}")
        await loading_anim("Getting Data", 3)
        clear_terminal()
        bot_ent = await client.get_entity('@ATF_AIRDROP_bot')
        await client.send_message(bot_ent, '/start')
        await asyncio.sleep(2)

        web_view = await client(functions.messages.RequestWebViewRequest(
            peer=bot_ent, 
            bot=bot_ent, 
            platform='android', 
            from_bot_menu=False,
            url='https://atfminers.asloni.online'
        ))
        
        raw_url = web_view.url
        init_data = urllib.parse.unquote(raw_url.split('tgWebAppData=')[1].split('&tgWebAppVersion')[0])
        
        user_encoded = init_data.split('user=')[1].split('&')[0]
        user_json = json.loads(urllib.parse.unquote(user_encoded))
        tg_id = str(user_json['id'])

        url = "https://atfminers.asloni.online/miner/index.php"
        
        login_params = {
            'action': "login",
            't': get_timestamp()
        }
        
        login_payload = {
            "initData": init_data,
            "tg_id": tg_id
        }
        
        base_headers = {
            'User-Agent': random.choice(USER_AGENTS),
            'Accept-Encoding': "gzip, deflate, br, zstd",
            'Content-Type': "application/json",
            'sec-ch-ua-platform': "\"Android\"",
            'sec-ch-ua': "\"Not:A-Brand\";v=\"99\", \"Android WebView\";v=\"145\", \"Chromium\";v=\"145\"",
            'sec-ch-ua-mobile': "?1",
            'x-telegram-init-data': init_data,
            'origin': "https://atfminers.asloni.online",
            'x-requested-with': "org.telegram.messenger",
            'sec-fetch-site': "same-origin",
            'sec-fetch-mode': "cors",
            'sec-fetch-dest': "empty",
            'referer': "https://atfminers.asloni.online/miner/index.html?v=100",
            'accept-language': "en,id-ID;q=0.9,id;q=0.8,en-US;q=0.7",
            'priority': "u=1, i"
        }

        resp_login = requests.post(url, params=login_params, data=json.dumps(login_payload), headers=base_headers)
        data_login = resp_login.json()
        
        user_data = data_login.get("user", {})
        username = user_data.get("username", "")
        first_name = user_data.get("first_name", "")
        wallet = user_data.get("wallet_address", "")
        public_key = user_data.get("wallet_public_key", "")
        
        display_name = username if username else first_name
        clear_terminal()
        print(f"{C}========================================{RESET}")
        print(f"{G}⛏️  ATF MINER AUTO MINING & BOOST ⛏️{RESET}")
        print(f"{C}========================================{RESET}")
        print(f"{W}Created By : {Y}SYNDICATEBOT NET{RESET}")
        print(f"{C}=============== {W}{get_current_time()}{W} ==============={RESET}")
        print(f"\n{G}🎉 Welcome {C}{display_name} {G}! 🎉{RESET}")
        clear_terminal()
        
        while True:
            current_ua = random.choice(USER_AGENTS)
            base_headers['User-Agent'] = current_ua
            
            print(f"{C}========================================{RESET}")
            print(f"{G}⛏️  ATF MINER AUTO MINING & BOOST ⛏️{RESET}")
            print(f"{C}========================================{RESET}")
            print(f"{W}Created By : {Y}SYNDICATEBOT NET{RESET}")
            print(f"{C}=============== {W}{get_current_time()}{W} ==============={RESET}")
            
            print(f"\n{Y}[*] Running Sync Wallet...{RESET}")
            try:
                params_sync = {'action': "sync_wallet", 't': get_timestamp()}
                payload_sync = {
                    "initData": init_data,
                    "tg_id": tg_id,
                    "wallet": wallet,
                    "public_key": public_key,
                }
                resp_sync = requests.post(url, params=params_sync, data=json.dumps(payload_sync), headers=base_headers)
                data_sync = resp_sync.json()
                
                if data_sync.get("status") == "success":
                    mined_balance = data_sync.get("user", {}).get("mined_balance", "Not found")
                    print(f"{G}[+] Sync Success | Mined Balance: {W}{mined_balance}{RESET}")
                else:
                    print(f"{R}[-] Sync Failed | Status: {data_sync.get('status', 'error')}{RESET}")
            except Exception as e:
                print(f"{R}[!] Error during Sync Wallet: {e}{RESET}")
            
            isu = random.randint(10, 15)
            print(f"\n{Y}[*] Starting Boost ({isu} Executions)...{RESET}")
            for i in range(1, isu):
                try:
                    params_boost = {'action': "activate_boost", 't': get_timestamp()}
                    payload_boost = {
                        "initData": init_data,
                        "tg_id": tg_id,
                        "display_preview": 100.188
                    }
                    resp_boost = requests.post(url, params=params_boost, data=json.dumps(payload_boost), headers=base_headers)
                    data_boost = resp_boost.json()

                    if data_boost.get("status") == "cooldown":
                        print(f"{Y}[!] Cooldown detected, sleeping 10s...{RESET}")
                        time.sleep(10)
                        continue

                    if data_boost.get("status") == "penalty":
                        remaining = int(data_boost.get("remaining", 0))
                        
                        for s in range(remaining, 0, -1):
                            sys.stdout.write(f"\r{R}[!] Penalty detected | waiting: {s}s   {RESET}")
                            sys.stdout.flush()
                            time.sleep(1)
                        
                        sys.stdout.write(f"\r{G}[+] Penalty cleared, resuming...{' '*20}\n{RESET}")
                        sys.stdout.flush()
                        continue

                    if data_boost.get("status") == "rate_limited":
                        for s in range(600, 0, -1):
                            sys.stdout.write(f"\r{R}[!] Rate limited | waiting: {s}s   {RESET}")
                            sys.stdout.flush()
                            time.sleep(1)
                        continue

                    if data_boost.get("status") == "success":
                        pending_reward = data_boost.get("pending_reward", "0")
                        msg = f"{G}[+][{i}] Pending Reward: {W}{pending_reward}{RESET}"
                    else:
                        status_boost = data_boost.get("status", "error")
                        msg = f"{R}[-][{i}] Failed | Status: {W}{status_boost}{RESET}"
                    
                except Exception as e:
                    msg = f"{R}[!][{i}] Error: Connection{RESET}"
                
                if i < 40:
                    start = random.randint(20, 30)
                    for c in range(start, 0, -1):
                        sys.stdout.write(f"\r{msg} {Y}| sleep: {c}s   {RESET}")
                        sys.stdout.flush()
                        time.sleep(1)
                else:
                    sys.stdout.write(f"\r{msg} {G}| Done!          \n{RESET}")
                    sys.stdout.flush()

            print(f"\n{Y}[*] Executing Claim...{RESET}")
            try:
                params_claim = {'action': "claim", 't': get_timestamp()}
                payload_claim = {
                    "initData": init_data,
                    "tg_id": tg_id,
                    "claim_preview": 1.1227
                }
                resp_claim = requests.post(url, params=params_claim, data=json.dumps(payload_claim), headers=base_headers)
                data_claim = resp_claim.json()

                if data_claim.get("status") == "success":
                    claimed_amount = data_claim.get("claimed_amount", "0")
                    print(f"{G}[+] Claim Success | Claimed Amount: {W}{claimed_amount}{RESET}")
                else:
                    print(f"{R}[-] Claim Failed | Status: {data_claim.get('status', 'error')}{RESET}")
            except Exception as e:
                print(f"{R}[!] Error during Claim: {e}{RESET}")

            print(f"\n{C}[*] Cycle complete. Restarting in 3 seconds...{RESET}")
            time.sleep(3)
            clear_terminal()
    else:
        print(f"{R}Invalid Choice. Exiting...{RESET}")
        sys.exit()

if __name__ == '__main__':
    asyncio.run(main())
