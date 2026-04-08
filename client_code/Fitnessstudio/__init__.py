from ._anvil_designer import FitnessstudioTemplate
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class Fitnessstudio(FitnessstudioTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    
    # Any code you write here will run before the form opens.
    data = anvil.server.call('get_kurse')
    self.repeating_panel_1.items = data