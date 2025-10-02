from kivy.app import App
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.uix.boxlayout import BoxLayout

class QuoteBoardApp(App):
    def build(self):
        self.layout = FloatLayout()
        
        # Save button
        save_btn = Button(text="Save Quote Board",
                          size_hint=(0.4, 0.1),
                          pos_hint={'x':0.3, 'y':0.4})
        
        self.layout.add_widget(save_btn)

        return self.layout

    def save_board(self, instance):
        # Popup to confirm save
        box = BoxLayout(orientation='vertical', padding=10, spacing=10)
        btn = Button(text="Confirm Save")

        popup = Popup(title="Save Quote Board",
                      content=box,
                      size_hint=(0.5,0.3))

        
        popup.open()

QuoteBoardApp().run()
