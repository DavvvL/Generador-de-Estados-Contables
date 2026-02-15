import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

class EstadoFinanciero:
    def __init__(self, parent, nombre, caso_idx, caso_nombre):
        self.parent = parent
        self.frame = ttk.Frame(self.parent)
        self.parent.add(self.frame, text=nombre)
        
        # Diccionarios para almacenar los widgets de entrada (Entry)
        self.entradas_activo_circulante = {}
        self.entradas_activo_no_circulante = {}
        self.entradas_pasivo = {}
        self.entradas_capital = {}

        # Definición de cuentas base
        self.cuentas_act_circulante = ["Caja", "Banco", "Inventario"]
        self.cuentas_act_no_circulante = [
            "Terrenos", "Edificios", "Mobiliario y equipo", 
            "Equipo de Cómputo", "Equipo de transporte", 
            "Gastos de Constitución", "Costos de Instalación"
        ]
        self.cuentas_pasivo = []
        self.cuentas_capital = ["Capital Social", "Utilidad / Pérdida del Ejercicio"]

        self._aplicar_reglas_de_caso(caso_idx)
        self._construir_interfaz(nombre, caso_nombre)

    def _aplicar_reglas_de_caso(self, caso_idx):
        """Añade cuentas dinámicas según el caso seleccionado."""
        if caso_idx == 0: # 1. Asiento de apertura
            pass # Usa las bases y el capital social que ya está por defecto
        elif caso_idx == 1: # 2. Compra en efectivo
            self.cuentas_act_circulante.append("IVA Acreditable")
        elif caso_idx == 2: # 3. Compra a crédito
            self.cuentas_act_circulante.append("IVA por Acreditar")
            self.cuentas_pasivo.extend(["Proveedores", "Acreedores Diversos"])
        elif caso_idx == 3: # 4. Compra combinada
            self.cuentas_act_circulante.extend(["IVA Acreditable", "IVA por Acreditar"])
            self.cuentas_pasivo.extend(["Proveedores", "Acreedores Diversos"])
        elif caso_idx == 4: # 5. Anticipo de clientes
            self.cuentas_pasivo.extend(["Anticipo de Clientes", "IVA Trasladado no cobrado"])
        elif caso_idx == 5: # 6. Compra de papelería
            self.cuentas_act_circulante.extend(["Papelería y Útiles", "IVA Acreditable", "IVA por Acreditar"])
            self.cuentas_pasivo.append("Acreedores Diversos")
        elif caso_idx == 6: # 7. Pago de rentas anticipadas
            self.cuentas_act_circulante.extend(["Rentas Pagadas por Anticipado", "IVA Acreditable"])

    def _construir_interfaz(self, nombre, caso_nombre):
        # --- Encabezado ---
        fecha_actual = datetime.now().strftime("%d/%m/%Y")
        header_frame = ttk.Frame(self.frame)
        header_frame.pack(fill="x", pady=10)
        
        ttk.Label(header_frame, text=f"Estado: {nombre}", font=("Arial", 14, "bold")).pack(side="left", padx=20)
        ttk.Label(header_frame, text=f"Tipo: {caso_nombre}", font=("Arial", 11, "italic")).pack(side="left", padx=20)
        ttk.Label(header_frame, text=f"Fecha: {fecha_actual}", font=("Arial", 12)).pack(side="right", padx=20)

        # --- Contenedor Principal (Columnas Izquierda y Derecha) ---
        main_frame = ttk.Frame(self.frame)
        main_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        left_frame = ttk.LabelFrame(main_frame, text="ACTIVOS (Columna Izquierda)")
        left_frame.pack(side="left", fill="both", expand=True, padx=5)
        
        right_frame = ttk.LabelFrame(main_frame, text="PASIVO Y CAPITAL (Columna Derecha)")
        right_frame.pack(side="right", fill="both", expand=True, padx=5)

        # --- Llenar Columna Izquierda ---
        ttk.Label(left_frame, text="Activo Circulante", font=("Arial", 10, "bold")).pack(anchor="w", pady=5)
        for cuenta in self.cuentas_act_circulante:
            self.entradas_activo_circulante[cuenta] = self._crear_fila(left_frame, cuenta)
            
        self.lbl_tot_act_circ = self._crear_fila_total(left_frame, "Activo Circulante Total:")

        ttk.Label(left_frame, text="Activo No Circulante", font=("Arial", 10, "bold")).pack(anchor="w", pady=(10, 5))
        for cuenta in self.cuentas_act_no_circulante:
            self.entradas_activo_no_circulante[cuenta] = self._crear_fila(left_frame, cuenta)
            
        self.lbl_tot_act_no_circ = self._crear_fila_total(left_frame, "Activo No Circulante Total:")
        self.lbl_tot_activo = self._crear_fila_total(left_frame, "ACTIVO TOTAL:", bold=True)

        # --- Llenar Columna Derecha ---
        ttk.Label(right_frame, text="Pasivo", font=("Arial", 10, "bold")).pack(anchor="w", pady=5)
        if not self.cuentas_pasivo:
            ttk.Label(right_frame, text="(Sin cuentas de pasivo iniciales)", foreground="gray").pack(anchor="w")
        for cuenta in self.cuentas_pasivo:
            self.entradas_pasivo[cuenta] = self._crear_fila(right_frame, cuenta)
            
        self.lbl_tot_pasivo = self._crear_fila_total(right_frame, "Pasivo Total:")

        ttk.Label(right_frame, text="Capital Contable", font=("Arial", 10, "bold")).pack(anchor="w", pady=(10, 5))
        for cuenta in self.cuentas_capital:
            self.entradas_capital[cuenta] = self._crear_fila(right_frame, cuenta)
            
        self.lbl_tot_capital = self._crear_fila_total(right_frame, "Capital Total:")
        self.lbl_tot_pas_cap = self._crear_fila_total(right_frame, "PASIVO + CAPITAL TOTAL:", bold=True)

        # --- Botón de Cálculo ---
        btn_frame = ttk.Frame(self.frame)
        btn_frame.pack(fill="x", pady=10)
        ttk.Button(btn_frame, text="Calcular Totales", command=self.calcular_totales).pack()

    def _crear_fila(self, parent, texto):
        frame = ttk.Frame(parent)
        frame.pack(fill="x", pady=2)
        ttk.Label(frame, text=texto, width=30).pack(side="left")
        entry = ttk.Entry(frame, width=15, justify="right")
        entry.insert(0, "0.00")
        entry.pack(side="right", padx=10)
        return entry

    def _crear_fila_total(self, parent, texto, bold=False):
        frame = ttk.Frame(parent)
        frame.pack(fill="x", pady=5)
        font_style = ("Arial", 10, "bold") if bold else ("Arial", 10)
        ttk.Label(frame, text=texto, width=30, font=font_style).pack(side="left")
        lbl_valor = ttk.Label(frame, text="$ 0.00", font=font_style, anchor="e", width=15)
        lbl_valor.pack(side="right", padx=10)
        return lbl_valor

    def _obtener_valor(self, entry):
        try:
            val = entry.get().replace(',', '')
            return float(val)
        except ValueError:
            return 0.0

    def calcular_totales(self):
        # Sumas Activo
        tot_act_circ = sum(self._obtener_valor(e) for e in self.entradas_activo_circulante.values())
        tot_act_no_circ = sum(self._obtener_valor(e) for e in self.entradas_activo_no_circulante.values())
        tot_activo = tot_act_circ + tot_act_no_circ

        # Sumas Pasivo y Capital
        tot_pasivo = sum(self._obtener_valor(e) for e in self.entradas_pasivo.values())
        tot_capital = sum(self._obtener_valor(e) for e in self.entradas_capital.values())
        tot_pas_cap = tot_pasivo + tot_capital

        # Actualizar etiquetas
        self.lbl_tot_act_circ.config(text=f"$ {tot_act_circ:,.2f}")
        self.lbl_tot_act_no_circ.config(text=f"$ {tot_act_no_circ:,.2f}")
        self.lbl_tot_activo.config(text=f"$ {tot_activo:,.2f}")

        self.lbl_tot_pasivo.config(text=f"$ {tot_pasivo:,.2f}")
        self.lbl_tot_capital.config(text=f"$ {tot_capital:,.2f}")
        self.lbl_tot_pas_cap.config(text=f"$ {tot_pas_cap:,.2f}")

        # Comprobación de partida doble
        if abs(tot_activo - tot_pas_cap) > 0.01:
            messagebox.showwarning("Descuadre detectado", "El Activo Total no cuadra con la suma de Pasivo + Capital.")


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Gestor de Estados Financieros")
        self.geometry("900x700")

        self.casos_disponibles = [
            "1. Asiento de apertura",
            "2. Compra en efectivo",
            "3. Compra a crédito",
            "4. Compra en efectivo y a crédito (combinada)",
            "5. Anticipo de clientes",
            "6. Compra de papelería",
            "7. Pago de rentas pagadas por anticipado"
        ]

        self._crear_panel_control()
        
        # Contenedor de pestañas
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

    def _crear_panel_control(self):
        control_frame = ttk.LabelFrame(self, text="Generar Nuevo Estado Financiero")
        control_frame.pack(fill="x", padx=10, pady=5)

        ttk.Label(control_frame, text="Nombre/Empresa:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.entry_nombre = ttk.Entry(control_frame, width=30)
        self.entry_nombre.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(control_frame, text="Caso/Operación:").grid(row=0, column=2, padx=5, pady=5, sticky="e")
        self.combo_casos = ttk.Combobox(control_frame, values=self.casos_disponibles, width=45, state="readonly")
        self.combo_casos.current(0)
        self.combo_casos.grid(row=0, column=3, padx=5, pady=5)

        ttk.Button(control_frame, text="Generar", command=self.generar_estado).grid(row=0, column=4, padx=10, pady=5)

    def generar_estado(self):
        nombre = self.entry_nombre.get().strip()
        if not nombre:
            messagebox.showerror("Error", "Por favor ingresa un nombre para el estado financiero.")
            return

        caso_idx = self.combo_casos.current()
        caso_nombre = self.combo_casos.get()
        
        # Crear nueva pestaña
        EstadoFinanciero(self.notebook, nombre, caso_idx, caso_nombre)
        self.entry_nombre.delete(0, 'end')

if __name__ == "__main__":
    app = App()
    app.mainloop()