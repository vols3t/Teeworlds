
import arcade
import socket
import threading

WIDTH, HEIGHT = 800, 600

class Game(arcade.Window):
    def __init__(self):
        super().__init__(WIDTH, HEIGHT, "Teeworlds")
        self.players = {}  
        self.user_id = None

        self.x = WIDTH // 2
        self.y = HEIGHT // 2

        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.connect(("127.0.0.1", 8888))
        addr = self.sock.getsockname()  
        self.user_id = f"{addr[0]}:{addr[1]}"

        threading.Thread(target=self.listen, daemon=True).start()

    def listen(self):
        buffer = ""
        while True:
            try:
                buffer += self.sock.recv(1024).decode()
                while "\n" in buffer:
                    line, buffer = buffer.split("\n", 1)
                    pid, coords = line.split("|")
                    x, y = map(float, coords.split(","))
                    self.players[pid] = (x, y)
            except:
                break

    def on_draw(self):
        self.clear()
        arcade.draw_circle_filled(self.x, self.y, 15, arcade.color.BLUE)
        
        for x, y in self.players.values():
            arcade.draw_circle_filled(x, y, 15, arcade.color.RED)

    def update(self, delta_time):
        self.sock.sendall(f"{self.x},{self.y}\n".encode())

    def on_key_press(self, key, modifiers):
        if key == arcade.key.W:
            self.y += 10
        if key == arcade.key.S:
            self.y -= 10
        if key == arcade.key.A:
            self.x -= 10
        if key == arcade.key.D:
            self.x += 10

Game()
arcade.run()