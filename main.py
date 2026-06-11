from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button

class MowFlowApp(App):
    def build(self):
            self.layout = BoxLayout(orientation='vertical', padding=20, spacing=10)
                    self.layout.add_widget(Label(text="MowFlow Login"))
                            self.email = TextInput(hint_text="Email", multiline=False)
                                    self.layout.add_widget(self.email)
                                            self.passw = TextInput(hint_text="Password", password=True, multiline=False)
                                                    self.layout.add_widget(self.passw)
                                                            btn = Button(text="Login")
                                                                    self.layout.add_widget(btn)
                                                                            return self.layout

                                                                            if __name__ == '__main__':
                                                                                MowFlowApp().run()
                                                                                