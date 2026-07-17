import os, json, base64, ssl, time, subprocess, pyautogui, urllib.request as ur

USER, PASS, TARGET, MSG = "your_login", "your_password", "Name#TAG", "hi"
PATH = r"C:\Riot Games\League of Legends\lockfile"

def req(p, m="GET", b=None):
    with open(PATH) as f: _, _, pt, pw, pr = f.read().split(':')
    auth = base64.b64encode(f"riot:{pw}".encode()).decode()
    h = {"Authorization": f"Basic {auth}", "Content-Type": "application/json"}
    conn = ur.urlopen(ur.Request(f"{pr}://127.0.0.1:{pt}{p}", json.dumps(b).encode() if b else None, h, method=m), context=ssl._create_unverified_context())
    return json.loads(conn.read()) if conn.length else None 

subprocess.Popen([r"C:\Riot Games\Riot Client\RiotClientServices.exe", "--launch-product=league_of_legends", "--launch-patchline=live"])
time.sleep(12)
pyautogui.write(USER); pyautogui.press('tab'); pyautogui.write(PASS); pyautogui.press('enter')

while not os.path.exists(PATH): time.sleep(2)
time.sleep(15)

name, tag = TARGET.split('#')
req("/lol-chat/v1/friend-requests", "POST", {"gameName": name, "tagLine": tag})

while True:
    friends = req("/lol-chat/v1/friends")
    found = [f for f in friends if f.get('gameName') == name and f.get('tagLine') == tag]
    if found:
        req(f"/lol-chat/v1/conversations/{found[0]['id']}/messages", "POST", {"body": MSG, "type": "chat"})
        break
    time.sleep(5)