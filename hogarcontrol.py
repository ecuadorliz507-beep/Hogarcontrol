import tkinter as tk
from tkinter import ttk, messagebox

# Ventana principal
ventana = tk.Tk()
ventana.title("HogarControl - Control de ingresos y gastos")
ventana.geometry("750x650")
ventana.resizable(False, False)

# Título
titulo = tk.Label(
    ventana,
    text="HOGARCONTROL",
    font=("Arial", 20, "bold")
)
titulo.pack(pady=15)

subtitulo = tk.Label(
    ventana,
    text="Sistema para administrar los ingresos y gastos del hogar",
    font=("Arial", 11)
)
subtitulo.pack()

# Área principal
contenido = tk.Frame(ventana)
contenido.pack(pady=25)

tk.Label(contenido, text="Concepto:").grid(row=0, column=0, padx=10, pady=10)
entrada_concepto = tk.Entry(contenido, width=30)
entrada_concepto.grid(row=0, column=1, padx=10, pady=10)

tk.Label(contenido, text="Monto:").grid(row=1, column=0, padx=10, pady=10)
entrada_monto = tk.Entry(contenido, width=30)
entrada_monto.grid(row=1, column=1, padx=10, pady=10)

tk.Label(contenido, text="Tipo:").grid(row=2, column=0, padx=10, pady=10)
tipo_movimiento = ttk.Combobox(
    contenido,
    values=["Ingreso", "Gasto"],
    state="readonly",
    width=27
)
tipo_movimiento.grid(row=2, column=1, padx=10, pady=10)
tipo_movimiento.set("Ingreso")

# Tabla de movimientos
tabla = ttk.Treeview(
    ventana,
    columns=("concepto", "tipo", "monto"),
    show="headings",
    height=8
)

tabla.heading("concepto", text="Concepto")
tabla.heading("tipo", text="Tipo")
tabla.heading("monto", text="Monto")

tabla.pack(pady=15)

# Iniciar aplicación
# Función para actualizar los totales
def actualizar_totales():
    ingresos = 0
    gastos = 0

    for movimiento in tabla.get_children():
        datos = tabla.item(movimiento, "values")
        monto = float(datos[2])

        if datos[1] == "Ingreso":
            ingresos += monto
        else:
            gastos += monto

    saldo = ingresos - gastos

    etiqueta_totales.config(
        text=f"Ingresos: B/. {ingresos:.2f}   "
             f"Gastos: B/. {gastos:.2f}   "
             f"Saldo: B/. {saldo:.2f}"
    )


# Función para registrar ingresos y gastos
def registrar_movimiento():
    concepto = entrada_concepto.get().strip()
    monto_texto = entrada_monto.get().strip().replace(",", ".")
    tipo = tipo_movimiento.get()

    if concepto == "" or monto_texto == "":
        messagebox.showwarning("Aviso", "Completa todos los campos.")
        return

    try:
        monto = float(monto_texto)
    except ValueError:
        messagebox.showerror("Error", "Escribe un monto válido.")
        return

    if monto <= 0:
        messagebox.showerror("Error", "El monto debe ser mayor que cero.")
        return

    tabla.insert(
        "",
        "end",
        values=(concepto, tipo, f"{monto:.2f}")
    )

    entrada_concepto.delete(0, tk.END)
    entrada_monto.delete(0, tk.END)

    actualizar_totales()


# Función para eliminar movimientos
def eliminar_movimiento():
    seleccionado = tabla.selection()

    if not seleccionado:
        messagebox.showwarning(
            "Aviso",
            "Selecciona un movimiento para eliminar."
        )
        return

    for elemento in seleccionado:
        tabla.delete(elemento)

    actualizar_totales()


# Botones del programa
botones = tk.Frame(ventana)
botones.pack(pady=5)

tk.Button(
    botones,
    text="Registrar movimiento",
    command=registrar_movimiento,
    bg="green",
    fg="white"
).pack(side="left", padx=5)

tk.Button(
    botones,
    text="Eliminar movimiento",
    command=eliminar_movimiento,
    bg="red",
    fg="white"
).pack(side="left", padx=5)

# Mostrar ingresos, gastos y saldo
etiqueta_totales = tk.Label(
    ventana,
    text="Ingresos: B/. 0.00   Gastos: B/. 0.00   Saldo: B/. 0.00",
    font=("Arial", 12, "bold")
)
etiqueta_totales.pack(pady=10)
ventana.mainloop()

