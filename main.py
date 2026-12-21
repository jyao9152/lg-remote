from kivy.app import App
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.storage.jsonstore import JsonStore
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.spinner import Spinner
from kivy.uix.widget import Widget

from infrared import InfraredManager
from lg_codes import LAYOUT, PROFILES, code_for

class LGRemoteApp(App):
    title = "LG Remote"

    def build(self):
        Window.clearcolor = (0.07, 0.07, 0.09, 1)
        self.ir = InfraredManager()
        self.store = JsonStore(self.user_data_dir + "/prefs.json")
        saved = self.store.get("tv")["profile"] if self.store.exists("tv") else None
        self.profile = saved if saved in PROFILES else "LG standard"
        self.buttons = {}

        root = BoxLayout(orientation="vertical", spacing=dp(8), padding=dp(12), size_hint_y=None)
        root.bind(minimum_height=root.setter("height"))
        self.message = Label(text=self.ir.status, size_hint_y=None, height=dp(48))
        root.add_widget(self.message)
        spinner = Spinner(text=self.profile, values=list(PROFILES), size_hint_y=None, height=dp(48))
        spinner.bind(text=self.select)
        root.add_widget(spinner)

        for keys in LAYOUT:
            row = BoxLayout(spacing=dp(8), size_hint_y=None, height=dp(56))
            for key in keys:
                if key is None:
                    row.add_widget(Widget())
                    continue
                red = key in ("Power", "OK")
                button = Button(text=key, background_normal="",
                                background_color=(0.65, 0, 0.2, 1) if red else (0.17, 0.18, 0.21, 1))
                button.bind(on_release=self.press)
                self.buttons[key] = button
                row.add_widget(button)
            root.add_widget(row)
        self.refresh()
        scroll = ScrollView()
        scroll.add_widget(root)
        return scroll

    def select(self, _, name):
        self.profile = name
        self.store.put("tv", profile=name)
        self.refresh()

    def refresh(self):
        for key, button in self.buttons.items():
            button.disabled = not self.ir.ready or code_for(key, self.profile) is None

    def press(self, button):
        try:
            self.ir.send(PROFILES[self.profile]["address"], code_for(button.text, self.profile))
            self.message.text = f"{button.text} : signal émis"
        except Exception as e:
            self.message.text = f"Non transmis : {e}"

if __name__ == "__main__":
    LGRemoteApp().run()
