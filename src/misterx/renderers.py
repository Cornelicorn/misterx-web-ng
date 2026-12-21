from django.forms.renderers import TemplatesSetting
from tabler_ui.renderers import ComboboxRendererMixin


class FormRenderer(ComboboxRendererMixin, TemplatesSetting):
    """
    Renders the selects of all forms as Tabler comboboxes. Unlike the renderer of tabler_ui, it also finds the widget
    templates of the project, e.g. misterx/task_select_widget.html
    """
