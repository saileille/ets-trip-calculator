from gui import window
import initialisation

initialisation.load_data()
initialisation.sort_lists()

program = window.Window()
program.mainloop()
