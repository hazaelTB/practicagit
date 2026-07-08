from kivymd.app import MDApp
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.screen import MDScreen

class MiApp(MDApp):
    def build(self):
        screen = MDScreen()
        
        btn = MDRaisedButton(
            text="¡Hola KivyMD!",
            pos_hint={"center_x": 0.5, "center_y": 0.5}
        )
        
        screen.add_widget(btn)
        return screen

if __name__ == "__main__":
    MiApp().run()