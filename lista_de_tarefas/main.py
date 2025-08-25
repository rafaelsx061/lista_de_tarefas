from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.core.window import Window

class TodoApp(App):
    def build(self):
        try:
            Window.size = (380, 680)
        except Exception:
            pass

        self.tasks = []

        root = BoxLayout(orientation='vertical', padding=12, spacing=12)

        title = Label(
            text='[b]Minha lista de tarefas[/b]',
            markup=True,
            size_hint_y=None,
            height=40,
            font_size='22sp',
            halign='center',
            valign='middle'
        )
        title.bind(size=lambda inst, val: setattr(inst, 'text_size', (inst.width, None)))

        row = BoxLayout(orientation='horizontal', size_hint_y=None, height=50, spacing=8)

        self.task_input = TextInput(
            hint_text='Digite uma tarefa...',
            multiline=False
        )

        add_btn = Button(
            text='Adicionar',
            size_hint_x=None, width=110,
            background_normal='',
            background_color=(0.15, 0.6, 0.25, 1), 
            bold=True,
            on_release=self.add_task
        )

        clear_btn = Button(
            text='Limpar lista',
            size_hint_x=None, width=120,
            background_normal='',
            background_color=(0.8, 0.2, 0.2, 1),  
            bold=True,
            on_release=self.clear_tasks
        )

        row.add_widget(self.task_input)
        row.add_widget(add_btn)
        row.add_widget(clear_btn)

        self.feedback = Label(
            text='',
            size_hint_y=None,
            height=18,
            color=(1, 0, 0, 1), 
            font_size='14sp',
            halign='left', valign='middle'
        )
        self.feedback.bind(size=lambda inst, val: setattr(inst, 'text_size', (inst.width, None)))

        scroll = ScrollView(size_hint=(1, 1))
        self.tasks_layout = GridLayout(
            cols=1,
            spacing=6,
            padding=(2, 2),
            size_hint_y=None
        )
        self.tasks_layout.bind(minimum_height=self.tasks_layout.setter('height'))
        scroll.add_widget(self.tasks_layout)

        root.add_widget(title)
        root.add_widget(row)
        root.add_widget(self.feedback)
        root.add_widget(scroll)

        self.task_input.bind(on_text_validate=lambda *_: self.add_task())

        return root

    def add_task(self, *_):
        """Adiciona a tarefa do TextInput, se válida; caso contrário, mostra um aviso."""
        text = (self.task_input.text or '').strip()

        if not text:
            self.feedback.text = 'Insira uma tarefa válida'
            return

        self.tasks.append(text)

        task_label = Label(
            text=f'• {text}',
            size_hint_y=None,
            halign='left', valign='middle',
            font_size='16sp'
        )
        def _update_sizes(inst, _val):
            inst.text_size = (inst.width - 8, None)
        task_label.bind(size=_update_sizes)

        def _update_height(inst, _val):
            inst.height = max(30, inst.texture_size[1] + 6)
        task_label.bind(texture_size=_update_height)

        _update_sizes(task_label, None)
        self.tasks_layout.add_widget(task_label)

        self.task_input.text = ''
        self.feedback.text = ''

    def clear_tasks(self, *_):
        """Remove todas as tarefas da tela e do estado."""
        self.tasks.clear()
        self.tasks_layout.clear_widgets()
        self.feedback.text = ''

if __name__ == '__main__':
    TodoApp().run()
