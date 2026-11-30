import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        testo = (self._view.importo_medio_minimo.value or "").strip()
        if testo == "":
            self._view.show_alert("Inserire un importo medio minimo.")
            return

        try:
            soglia = float(testo.replace(",", "."))
        except ValueError:
            self._view.show_alert("Errore: l'importo deve essere un numero.")
            return

        if not soglia >= 0:
            self._view.show_alert("Errore: l'importo non può essere negativo.")
            return

        self._model.costruisci_grafo(soglia)

        self._view.lista_visualizzazione.controls.clear()
        if self._model.get_num_nodes() == 0:
            self._view.update()
            self._view.show_alert("Errore: impossibile leggere i dati dal database.")
            return

        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di Filiali: {self._model.get_num_nodes()}"))
        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di Collegamenti: {self._model.get_num_edges()}"))

        for numero, (filiale_1, filiale_2, dati) in enumerate(self._model.get_all_edges(), start=1):
            self._view.lista_visualizzazione.controls.append(
                ft.Text(
                    f"{numero}) [{filiale_1} -> {filiale_2}] -- Importo medio per bonifico: € {dati['weight']:.2f}"))

        self._view.update()
