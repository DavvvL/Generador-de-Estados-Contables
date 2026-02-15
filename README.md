# Gestor de Estados Financieros

Una aplicación de escritorio ligera construida con Python y `tkinter` diseñada para generar, visualizar y editar múltiples estados financieros de forma simultánea. 

La aplicación se adapta dinámicamente al tipo de operación contable seleccionada, agregando automáticamente las cuentas correspondientes de Activo, Pasivo y Capital según el caso (ej. compras a crédito, pago de rentas anticipadas, etc.).

## Características Principales

* **Gestión por Pestañas:** Permite trabajar con varios estados financieros al mismo tiempo sin perder la información.
* **Cuentas Dinámicas:** Soporta 7 casos operativos diferentes. Dependiendo de la operación elegida, el sistema inyecta automáticamente cuentas como *IVA Acreditable*, *Proveedores* o *Anticipo de Clientes* en la columna correcta.
* **Estructura Clásica:** Divide visualmente los datos en Activos (columna izquierda) y Pasivo + Capital (columna derecha).
* **Cálculo y Validación:** Suma automáticamente los totales y emite una alerta si detecta un descuadre en la ecuación contable básica (Activo = Pasivo + Capital).
* **Encabezados Automáticos:** Registra el nombre de la empresa, el tipo de operación y la fecha actual de generación.

## Requisitos

* **Python 3.6 o superior.**
* Módulo `tkinter` (Normalmente viene preinstalado con la biblioteca estándar de Python).
