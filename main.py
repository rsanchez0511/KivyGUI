from kivymd.app import MDApp
from kivy.lang import Builder 
from kivy.core.window import Window 
from kivy.uix.screenmanager import Screen
from UserData import save_user, verify_user
from kivymd.app import MDApp
from kivy.uix.screenmanager import ScreenManager, Screen
from UserData import save_user, verify_user
import hashlib


class testApp(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
    pass

class MyApp(MDApp):
    def build(self):
        self.theme_cls.theme_style = "Dark"
        return testApp()
    def on_start(self):
        username_field = self.root.ids.username_field
        password_field = self.root.ids.password_field

        username_field.bind(focus=self.on_focus_username)
        password_field.bind(focus=self.on_focus_password)

    def on_focus_username(self, instance, value):
        if value:  # When focused
            instance.hint_text = ""
        else:
            if instance.text == "":
                instance.hint_text = "Username"

    def on_focus_password(self, instance, value):
       if value:
          instance.hint_text = ""
       else:
           if instance.text == "":
               instance.hint_text = "Password"



if __name__ == '__main__':
    Window.size = (360,640)
    Builder.load_file("main.kv")
    MyApp().run()