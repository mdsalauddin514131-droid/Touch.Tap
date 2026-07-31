import socket
import threading

def receive_messages(sock):
    while True:
        try:
            message = sock.recv(1024).decode('utf-8')
            if not message:
                break
            print(f"\n[प्राप्त हुआ]: {message}")
            print("आप: ", end="", flush=True)
        except:
            break

def start_wifi_chat():
    while True:
        print("\n--- लोकल वाई-फाई / हॉटस्पॉट चैट नोड ---")
        mode = input("मोड चुनें - (1) होस्ट (Server) बनें  (2) किसी से जुड़ें (Client) (बाहर जाने के लिए 'q'): ").strip()
        
        if mode.lower() == 'q':
            break

        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

        active_socket = None

        if mode == '1':
            host = '0.0.0.0'
            port = 5000
            try:
                sock.bind((host, port))
                sock.listen(1)
                print("\n[+] वाई-फाई कनेक्शन का इंतज़ार किया जा रहा है...")
                conn, addr = sock.accept()
                print(f"[+] सफलतापूर्वक जुड़ गया इससे: {addr}")
                active_socket = conn
            except Exception as e:
                print(f"[-] होस्टिंग त्रुटि: {e}")
                sock.close()
                continue

        elif mode == '2':
            target_ip = input("सामने वाले का IP एड्रेस दर्ज करें (जैसे 192.168.43.1): ").strip()
            port = 5000
            print(f"[+] {target_ip}:{port} से कनेक्ट हो रहा है...")
            try:
                sock.connect((target_ip, port))
                print("[+] सफलतापूर्वक कनेक्ट हो गया!")
                active_socket = sock
            except Exception as e:
                print(f"[-] कनेक्शन विफल: {e}")
                sock.close()
                continue
        else:
            print("[-] गलत विकल्प! 1 या 2 चुनें।")
            continue

        if active_socket:
            threading.Thread(target=receive_messages, args=(active_socket,), daemon=True).start()

            print("\nचैट शुरू! मैसेज टाइप करें ('exit' लिखकर बाहर जाएं):\n")
            while True:
                try:
                    msg = input("आप: ")
                    if msg.lower() == 'exit':
                        active_socket.close()
                        break
                    active_socket.send(msg.encode('utf-8'))
                except:
                    print("[-] कनेक्शन टूट गया।")
                    break
        
        sock.close()

if __name__ == "__main__":
    start_wifi_chat()
    
    