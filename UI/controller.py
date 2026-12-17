import flet as ft

class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model

    def handle_creaGrafo(self, e):

        try:
            num_voli = int(self._view.txtNumVoliMinimo.value)
        except ValueError and TypeError:
            self._view.show_alert(f"Errore nel campo NumeroVoli: {e}")
            return
        if num_voli <= 0:
            self._view.show_alert(f"Inserisci un numero positivo > 0: {e}")
            return

        self._model._graph.clear()
        self._model.build_graph(num_voli)

        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(
            ft.Text(f"Grafo creato: {self._model._graph.number_of_nodes()} nodi - {self._model._graph.number_of_edges()} nodi")
        )

        self._view.ddStatoPartenza.disabled = False
        self._view.btnStatiRaggiungibili.disabled = False
        self._view.ddStatoPartenza.options.clear()
        self.popola_dropdown(self._view.ddStatoPartenza)

        self._view.txtNumStati.disabled = False
        self._view.btnCercaItinerario.disabled = False

        self._view.update_page()

    def handle_statiRaggiungibili(self, e):
        try:
            starter_node = self._view.ddStatoPartenza.value
        except Exception as e:
            self._view.show_alert(f"Scegli un valore per la Drop Down: {e}")
            return
        if starter_node is None:
            self._view.show_alert(f"Scegli un valore per la Drop Down: {e}")
            return

        neighbours = self._model.get_stati_raggiungibili(starter_node)
        self._view.txt_result.controls.clear()
        for neighbour in neighbours:
            self._view.txt_result.controls.append(
                ft.Text(f"{neighbour[0]} - {neighbour[1]} voli")
            )
        self._view.update_page()


    def popola_dropdown(self, dropdown):
        dropdown.options.clear()

        for n in self._model._graph.nodes():
            dropdown.options.append(
                ft.dropdown.Option(text=n, key=n)
            )