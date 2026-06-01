# Simulador de Chatbot de Pedidos Gastronómicos
### Trabajo Práctico Integrador - Cátedra de Organización Empresarial
**Tecnicatura Universitaria en Programación (TUP)**

---

## Integrantes
* **Fernandez Martin** (Comisión 4) – DNI: 48.400.007
* **Fernandez Facundo** (Comisión 14) – DNI: 45.456.939

**Cuerpo de Docentes:**
* **Titular:** Prof. Gabriela Martínez  
* **Adjuntos:** Prof. Carolina Bruno, Prof. Mario Raúl López, Prof. Andrea Ramos  

---

## Descripción del Proyecto
Este proyecto consiste en el desarrollo de un Simulador de Chatbot automatizado para la gestión y toma de pedidos de una organización gastronómica vía WhatsApp. La solución de software fue codificada de manera estructurada en Python, implementando una Máquina de Estados Finita que garantiza una correlación absoluta y coherencia estructural entre el modelo conceptual diseñado en la notación estándar BPMN 2.0 y la lógica algorítmica aplicada.

El bot administra el flujo del negocio de punta a punta: desde el despliegue dinámico de menús con control de stock, hasta la bifurcación condicional por métodos de despacho (Retiro/Delivery), validaciones de cobertura geográfica, regulaciones de edad para expendio de alcohol y emisión de la factura proforma final.

---

## Arquitectura Técnica y Gestión de Estados
El sistema opera mediante un bucle de control continuo (while) gobernado por una variable de estado que conserva la "memoria" de la conversación en cada ciclo, permitiendo transiciones limpias entre los siguientes nodos operativos:

* **ESTADO 0 (BIENVENIDA_COMIDA):** Despliegue interactivo del menú gastronómico (9 opciones) y validación de stock físico en tiempo real.
* **ESTADO 1 (SELECCION_BEBIDA):** Presentación de alternativas de bebidas e identificación automatizada de productos regulados.
* **ESTADO 2 (VALIDACION_EDAD):** Compuerta lógica regulatoria (XOR). Evalúa si el usuario cumple con la mayoría de edad para la compra de alcohol.
* **ESTADO 3 (METODO_DESPACHO):** Bifurcación del flujo logístico entre las modalidades de "Retiro en local" o "Delivery".
* **ESTADO 4 (VALIDACION_BARRIO):** Filtro geográfico y asignación dinámica de costos de envío basados en las zonas de cobertura (Centro, Godoy Cruz, Guaymallén).
* **ESTADO 5 (CONFIRMACION_PAGO):** Consolidación contable del pedido (factura proforma desagregada), selección de pasarela de pago simulada, impacto permanente en stock y cierre seguro de la sesión.

---

## Robustez y Manejo del "Camino Infeliz" (Unhappy Path)
En cumplimiento estricto con los criterios de resiliencia exigidos por la cátedra, el sistema intercepta y mitiga de forma explícita cualquier excepción en la entrada de datos sin el uso de bloques intrusivos como try/except, empleando validaciones condicionales nativas:

1. **Validación de Tipo de Dato:** Uso de métodos como .isdigit() para capturar entradas alfabéticas erróneas cuando se solicitan valores numéricos (ej. en el ingreso de la edad), evitando la ruptura del programa.
2. **Índices Fuera de Rango:** Control estricto de opciones en los menús interactivos, redesplegando la interfaz de manera controlada ante ingresos inválidos.
3. **Exclusión Geográfica:** Desvío operativo controlado cuando un domicilio se encuentra fuera de la zona de reparto, ofreciendo alternativas de mitigación (cambio a retiro o cancelación de sesión).

---

## Instalación y Despliegue
Para clonar, ejecutar y testear de forma local este simulador en cualquier entorno CLI, siga estos sencillos comandos:

### 1. Clonar el repositorio
```bash
git clone [https://github.com/](https://github.com/)[MartinFernandez1103]/[TPI-Organizacion-Empresarial].git
cd [TPI-Organizacion-Empresarial]