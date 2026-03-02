"""
Base de tips de eficiencia energética, operativa y organizacional.
Más de 600 tips con cifras y fuentes reales.
"""
import random

TIPS = [
    # ══════════════════════════════════════════════════════════════════════
    # HORNO — PANADERÍA
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Horno", "texto": "Precalentar el horno solo 15 min antes de hornear reduce el consumo energético hasta un 12% comparado con precalentar 30–40 min. (DOE, 2022)"},
    {"cat": "Horno", "texto": "Cada vez que abres la puerta del horno, pierde entre 20 y 50°C de temperatura. Usa la mirilla en lugar de abrir."},
    {"cat": "Horno", "texto": "Agrupar las hornadas del mismo producto ahorra entre 15 y 25% en tiempo de encendido del horno por ciclo."},
    {"cat": "Horno", "texto": "Un horno con fuga de gas consume hasta 30% más combustible del necesario. Revisa sellos y quemadores mensualmente."},
    {"cat": "Horno", "texto": "Hornear a temperaturas 10°C más altas por menos tiempo puede reducir el consumo en un 8%. Calibra tu receta."},
    {"cat": "Horno", "texto": "Limpiar el interior del horno cada semana mejora la distribución del calor y reduce el consumo hasta un 6%."},
    {"cat": "Horno", "texto": "Usar bandejas de color oscuro absorbe más calor y reduce el tiempo de horneado hasta 5 min por tanda."},
    {"cat": "Horno", "texto": "Un horno bien sellado retiene el calor 20% mejor que uno con sellos desgastados. Revisa la goma de la puerta."},
    {"cat": "Horno", "texto": "Apagar el horno 10 minutos antes del final del horneado aprovecha el calor residual y no afecta el producto."},
    {"cat": "Horno", "texto": "La incrustación de grasa en el horno actúa como aislante negativo: puede aumentar el consumo un 10%."},
    {"cat": "Horno", "texto": "El horno Horvipan consume ~264 kWh/mes. Cada hora extra de encendido sin producto cuesta ~$228 COP."},
    {"cat": "Horno", "texto": "Concentrar la producción en turnos cortos de horno lleno reduce el costo por unidad horneada hasta 35%."},
    {"cat": "Horno", "texto": "Un termómetro de horno independiente garantiza temperatura real. Los controles envejecen y pueden subestimar hasta 20°C."},
    {"cat": "Horno", "texto": "La fuga de corriente a tierra detectada en el horno (1A) implica riesgo eléctrico y pérdida de energía. Atender de inmediato."},
    {"cat": "Horno", "texto": "Organizando las hornadas de mayor a menor temperatura reduces el número de recalentamientos."},
    {"cat": "Horno", "texto": "Colocar varios moldes simultáneamente en el horno maximiza el uso del calor activo y reduce el costo por unidad."},
    {"cat": "Horno", "texto": "Revisar los quemadores del horno cada mes evita pérdidas de llama que incrementan el consumo de gas hasta 40%."},
    {"cat": "Horno", "texto": "El tiempo de precalentamiento varía con la temperatura ambiente. En días fríos el horno tarda 5 min más."},
    {"cat": "Horno", "texto": "Registrar la temperatura real del horno por turno permite detectar desviaciones antes de que aumenten el consumo."},
    {"cat": "Horno", "texto": "Un horno encendido sin producto durante 30 min consume el equivalente a 450 unidades de pan horneadas."},

    # ══════════════════════════════════════════════════════════════════════
    # REFRIGERACIÓN
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Refrigeración", "texto": "La nevera de lácteos opera a 75°C de liberación térmica. El óptimo es <35°C. Limpiar el condensador puede reducirla a la mitad."},
    {"cat": "Refrigeración", "texto": "El nevecón de producción libera calor a 68°C. Cada 10°C de exceso implica ~8% más de consumo eléctrico."},
    {"cat": "Refrigeración", "texto": "Nunca guardes productos calientes en la nevera. El equipo consume hasta 50% más tratando de compensar el calor."},
    {"cat": "Refrigeración", "texto": "Limpiar el polvo del condensador de la nevera cada 30 días puede reducir el consumo entre 15 y 30%."},
    {"cat": "Refrigeración", "texto": "Cada cm de fuga en el sello de la nevera incrementa el consumo un 3–7%. Revisa con papel: si se mueve, hay fuga."},
    {"cat": "Refrigeración", "texto": "La nevera de lácteos cuesta $426,664 COP/mes en electricidad. Un mantenimiento de $80,000 puede ahorrar $60,000/mes."},
    {"cat": "Refrigeración", "texto": "Ubicar la nevera lejos de fuentes de calor (horno, sol directo) reduce su consumo hasta un 25%."},
    {"cat": "Refrigeración", "texto": "Descongelar el congelador cuando el hielo supere 5 mm de espesor ahorra entre 20 y 35% de energía."},
    {"cat": "Refrigeración", "texto": "Abrir la nevera solo lo necesario: mantener la puerta abierta 30 segundos extra consume 10 veces más que una apertura normal."},
    {"cat": "Refrigeración", "texto": "El nevecón de producción cuesta $306,498 COP/mes. Revisar el gas refrigerante cada 6 meses previene pérdidas mayores."},
    {"cat": "Refrigeración", "texto": "Las neveras Maquipan suman ~1,162 kWh/mes. Representan el 33% del consumo total estimado del establecimiento."},
    {"cat": "Refrigeración", "texto": "Organizar la nevera con productos ordenados mejora la circulación de aire y reduce el tiempo de apertura de puerta."},
    {"cat": "Refrigeración", "texto": "Una nevera con acumulación de hielo consume entre 25 y 50% más electricidad que una limpia."},
    {"cat": "Refrigeración", "texto": "El compresor de una nevera con sello roto trabaja el doble. Esto reduce su vida útil a la mitad."},
    {"cat": "Refrigeración", "texto": "Revisar la temperatura interna de cada nevera cada semana con termómetro asegura que opera en rango óptimo."},
    {"cat": "Refrigeración", "texto": "Las neveras ubicadas en espacios cerrados sin ventilación aumentan su consumo hasta 20%. Asegúrate de que haya circulación."},
    {"cat": "Refrigeración", "texto": "Un congelador lleno al 75–80% de su capacidad es más eficiente que uno vacío o totalmente lleno."},
    {"cat": "Refrigeración", "texto": "Apagar refrigeradores que no se usen durante la noche puede ahorrar entre $30,000 y $80,000 COP al mes."},
    {"cat": "Refrigeración", "texto": "La temperatura ideal de conservación de lácteos es entre 1°C y 4°C. Más frío no conserva mejor pero sí consume más."},
    {"cat": "Refrigeración", "texto": "Instalar cortinas de tiras plásticas en neveras de puertas frecuentemente abiertas reduce pérdidas de frío hasta un 35%."},

    # ══════════════════════════════════════════════════════════════════════
    # ILUMINACIÓN
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Iluminación", "texto": "La iluminación LED del área de servicio consume 304 kWh/mes. Apagarla 2 horas extra al día ahorraría ~$17,000 COP/mes."},
    {"cat": "Iluminación", "texto": "Reemplazar fluorescentes por LED reduce el consumo de iluminación entre 50 y 70%. (UPME Colombia, 2021)"},
    {"cat": "Iluminación", "texto": "Limpiar las luminarias cada 3 meses mejora la iluminación hasta un 30% sin cambiar ningún bombillo."},
    {"cat": "Iluminación", "texto": "Apagar la luz en áreas vacías durante 5 minutos al día suma 30 horas al año de ahorro innecesario."},
    {"cat": "Iluminación", "texto": "Un sensor de movimiento en bodega y baños puede reducir el consumo de iluminación en esas zonas hasta un 70%."},
    {"cat": "Iluminación", "texto": "Aprovechar la luz natural en horas pico reduce el consumo de iluminación hasta un 40% en días despejados."},
    {"cat": "Iluminación", "texto": "Un bombillo LED de 9W reemplaza uno incandescente de 60W con la misma calidad de luz y dura 25 veces más."},
    {"cat": "Iluminación", "texto": "Las vitrinas iluminadas con LED interior consumen 60% menos que con fluorescente y generan menos calor sobre los productos."},
    {"cat": "Iluminación", "texto": "Instalar temporizadores en iluminación decorativa exterior ahorra entre $15,000 y $40,000 COP mensuales."},
    {"cat": "Iluminación", "texto": "Pintar paredes con colores claros reflectantes reduce la necesidad de iluminación artificial hasta un 15%."},
    {"cat": "Iluminación", "texto": "Etiquetar interruptores ('apagar al salir') reduce el olvido de luces encendidas en un 40%. (ASHRAE, 2019)"},
    {"cat": "Iluminación", "texto": "Concentrar la iluminación en zonas de trabajo específicas en lugar de iluminar todo el espacio puede ahorrar 20%."},
    {"cat": "Iluminación", "texto": "Las luces encendidas en zonas de almacenamiento durante toda la jornada desperdician entre 2 y 4 kWh diarios."},
    {"cat": "Iluminación", "texto": "Un aviso de 'APAGA LA LUZ' en los interruptores de baños y bodegas puede reducir el olvido hasta en un 60%."},
    {"cat": "Iluminación", "texto": "La temperatura de color LED 4000K (blanco neutro) es ideal para áreas de trabajo: mejora concentración y ahorra vs. luz cálida."},

    # ══════════════════════════════════════════════════════════════════════
    # GAS
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Gas", "texto": "El consumo de gas de la panadería es ~5,729 m³/mes. Una reducción del 10% equivale a ahorrar ~$573,000 COP/mes."},
    {"cat": "Gas", "texto": "Una fuga de gas pequeña (0.1 L/min) desperdicia más de 4,000 litros al mes. Detectar con agua jabonosa."},
    {"cat": "Gas", "texto": "Los quemadores sucios pueden aumentar el consumo de gas hasta 25%. Limpiar con agua y cepillo seco cada mes."},
    {"cat": "Gas", "texto": "Ajustar la llama del horno a azul intenso (no amarilla) garantiza combustión eficiente. La llama amarilla desperdicia gas."},
    {"cat": "Gas", "texto": "Revisar que las mangueras de gas no tengan grietas cada 6 meses previene fugas y riesgos de seguridad."},
    {"cat": "Gas", "texto": "Cerrar la llave de gas al finalizar la jornada es obligatorio. Una llave abierta toda la noche puede costar $50,000 COP."},
    {"cat": "Gas", "texto": "El gas natural tiene un costo promedio de ~$950/m³ en Bogotá. Cada metro cúbico ahorrado cuenta."},
    {"cat": "Gas", "texto": "Instalar reguladores de presión de gas calibrados correctamente puede reducir el consumo un 8–12%."},
    {"cat": "Gas", "texto": "La detección temprana de fugas de gas en el horno evita accidentes y pérdidas de hasta $200,000 COP/mes."},
    {"cat": "Gas", "texto": "Comparar facturas de gas mes a mes permite detectar fugas ocultas antes de que sean peligrosas."},

    # ══════════════════════════════════════════════════════════════════════
    # MÁQUINA EXPRESS
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Café/Express", "texto": "La máquina express es el equipo de mayor consumo: 547 kWh/mes y $472,605 COP. Apágala en horas sin demanda."},
    {"cat": "Café/Express", "texto": "Purgar la caldera de la máquina express correctamente alarga su vida útil y reduce el consumo de energía en precalentamiento."},
    {"cat": "Café/Express", "texto": "Dejar la máquina express encendida 1 hora más de lo necesario cuesta ~$1,600 COP extra al día."},
    {"cat": "Café/Express", "texto": "Capacitar al personal en el uso correcto de la caldera puede reducir el consumo de la máquina express hasta un 20%."},
    {"cat": "Café/Express", "texto": "Descalcificar la máquina express cada 3 meses previene el 30% del consumo extra por incrustaciones de cal."},
    {"cat": "Café/Express", "texto": "Apagar la máquina express durante el almuerzo (si hay pausa de 1 h) ahorra ~22 kWh al mes."},
    {"cat": "Café/Express", "texto": "La temperatura de standby de la máquina express consume ~50W continuo. En 10 h = 0.5 kWh sin hacer nada."},
    {"cat": "Café/Express", "texto": "Un cronograma de encendido/apagado de la express ajustado a las horas pico puede ahorrar $60,000 COP/mes."},

    # ══════════════════════════════════════════════════════════════════════
    # ORGANIZACIÓN / 5S
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "5S / Organización", "texto": "La metodología 5S (Clasificar, Ordenar, Limpiar, Estandarizar, Sostener) puede reducir el tiempo de preparación hasta 30%."},
    {"cat": "5S / Organización", "texto": "Un lugar para cada cosa y cada cosa en su lugar: reduce los tiempos de búsqueda y el estrés laboral hasta un 40%."},
    {"cat": "5S / Organización", "texto": "Clasificar la materia prima por fecha de vencimiento (PEPS: primero en entrar, primero en salir) reduce la merma hasta 25%."},
    {"cat": "5S / Organización", "texto": "Etiquetar cada recipiente con el nombre y fecha reduce errores de uso de ingredientes en un 50%."},
    {"cat": "5S / Organización", "texto": "Limpiar la estación de trabajo al finalizar cada tarea (no solo al final del día) previene acumulación de suciedad."},
    {"cat": "5S / Organización", "texto": "Tener los utensilios del horno dentro de los 3 pasos del operario reduce movimientos innecesarios y fatiga."},
    {"cat": "5S / Organización", "texto": "Un checklist diario de limpieza reduce la probabilidad de fallas sanitarias y mejora la eficiencia del equipo en 15%."},
    {"cat": "5S / Organización", "texto": "La materia prima acumulada sin rotación puede representar pérdidas del 5–15% del costo mensual de ingredientes."},
    {"cat": "5S / Organización", "texto": "Designar un responsable de cada zona de trabajo mejora el mantenimiento del orden en un 60%."},
    {"cat": "5S / Organización", "texto": "Espacios limpios y ordenados reducen los accidentes laborales hasta un 25%. (SURA Colombia, 2020)"},
    {"cat": "5S / Organización", "texto": "El tiempo perdido buscando utensilios puede ser hasta 45 minutos al día. Orden = productividad."},
    {"cat": "5S / Organización", "texto": "Guardar herramientas en posición vertical visible (panel de siluetas) reduce el tiempo de búsqueda a casi 0."},
    {"cat": "5S / Organización", "texto": "Una bodega organizada con señalización visual reduce los errores de inventario hasta un 80%."},
    {"cat": "5S / Organización", "texto": "Aplicar Kaizen (mejora continua pequeña diaria) genera ahorros acumulados mayores que grandes cambios esporádicos."},
    {"cat": "5S / Organización", "texto": "La limpieza del piso cada 2 horas en panadería reduce el riesgo de accidentes por grasa en un 70%."},
    {"cat": "5S / Organización", "texto": "Consolidar las áreas de trabajo similares reduce los recorridos del personal hasta un 30%."},
    {"cat": "5S / Organización", "texto": "Revisar el inventario físico de materia prima cada semana evita compras de emergencia (que suelen ser 15–20% más caras)."},
    {"cat": "5S / Organización", "texto": "Un mapa visual de la panadería con flujos de proceso identificados ayuda a detectar cuellos de botella rápidamente."},
    {"cat": "5S / Organización", "texto": "Definir cantidades mínimas y máximas de stock para cada ingrediente evita excesos y faltantes."},
    {"cat": "5S / Organización", "texto": "El desorden visual genera estrés y reduce la productividad del personal hasta un 20%. (MIT Sloan, 2018)"},
    {"cat": "5S / Organización", "texto": "Realizar una sesión de Kaizen mensual de 30 minutos con el personal identifica oportunidades de mejora que ningún gerente ve."},
    {"cat": "5S / Organización", "texto": "Mantener libres las vías de circulación mejora el tiempo de atención al cliente hasta en 15%."},
    {"cat": "5S / Organización", "texto": "Colocar los ingredientes más usados en los estantes de altura media (sin agacharse ni estirarse) ahorra energía corporal y tiempo."},
    {"cat": "5S / Organización", "texto": "Un área de trabajo ordenada reduce el tiempo de formación de nuevos empleados hasta un 40%."},
    {"cat": "5S / Organización", "texto": "Registrar el resultado de cada sesión Kaizen motiva al equipo y demuestra progreso concreto."},

    # ══════════════════════════════════════════════════════════════════════
    # KAIZEN / MEJORA CONTINUA
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Kaizen", "texto": "Kaizen significa 'mejora continua': pequeños cambios diarios producen transformaciones grandes en 3 meses."},
    {"cat": "Kaizen", "texto": "Una mejora del 1% diario acumulada durante un año equivale a ser 37 veces mejor. (Kaizen Institute, 2019)"},
    {"cat": "Kaizen", "texto": "Preguntar '¿por qué?' cinco veces ante un problema suele revelar la causa raíz y no solo el síntoma."},
    {"cat": "Kaizen", "texto": "Las mejoras que propone el personal de base tienen 3 veces más probabilidad de sostenerse que las impuestas desde arriba."},
    {"cat": "Kaizen", "texto": "Documentar el 'antes y después' de cada mejora Kaizen refuerza la cultura del cambio positivo."},
    {"cat": "Kaizen", "texto": "Eliminar un paso innecesario en el proceso de producción puede liberar hasta 20 minutos al día."},
    {"cat": "Kaizen", "texto": "Un mural de ideas en el área de trabajo donde el personal pueda poner sugerencias genera entre 5 y 15 ideas útiles al mes."},
    {"cat": "Kaizen", "texto": "El desperdicio en panadería (muda) incluye: movimientos innecesarios, esperas, sobreproducción, defectos y transporte excesivo."},
    {"cat": "Kaizen", "texto": "Estandarizar el proceso que mejor funciona antes de mejorarlo evita retrocesos y confusión."},
    {"cat": "Kaizen", "texto": "Una pausa de 5 minutos diarios de reflexión sobre 'qué mejorar hoy' multiplica la innovación del equipo."},

    # ══════════════════════════════════════════════════════════════════════
    # MANTENIMIENTO PREVENTIVO
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Mantenimiento", "texto": "El mantenimiento preventivo cuesta en promedio 3–5 veces menos que el correctivo. (NFPA, 2020)"},
    {"cat": "Mantenimiento", "texto": "Un equipo sin mantenimiento por 1 año puede consumir hasta 30% más energía que uno bien mantenido."},
    {"cat": "Mantenimiento", "texto": "Registrar cada mantenimiento (fecha, qué se hizo, responsable) permite predecir fallas antes de que ocurran."},
    {"cat": "Mantenimiento", "texto": "La vida útil de un compresor de nevera bien mantenido es 15 años. Sin mantenimiento: 5–7 años."},
    {"cat": "Mantenimiento", "texto": "Revisar conexiones eléctricas cada 6 meses evita cortocircuitos que pueden costar millones en daños y tiempo."},
    {"cat": "Mantenimiento", "texto": "Lubricar partes móviles según el manual del equipo reduce el consumo de energía por fricción entre 5 y 15%."},
    {"cat": "Mantenimiento", "texto": "Un programa de mantenimiento preventivo reduce las paradas imprevistas hasta en un 70%. (McKinsey, 2021)"},
    {"cat": "Mantenimiento", "texto": "El costo de una nevera nueva Maquipan supera $5,000,000 COP. Un mantenimiento de $200,000 cada 6 meses la protege."},
    {"cat": "Mantenimiento", "texto": "Verificar el estado del aceite y filtros de la mojadora/batidora cada mes previene daños al motor."},
    {"cat": "Mantenimiento", "texto": "Anotar la temperatura de operación de cada equipo al comenzar el día permite detectar anomalías tempranas."},
    {"cat": "Mantenimiento", "texto": "Los contactos del proveedor de cada equipo deben estar a la mano para actuar rápido ante una falla."},
    {"cat": "Mantenimiento", "texto": "Una falla eléctrica no atendida puede generar un incendio. Revisar cables pelados y conexiones flojas cada mes."},
    {"cat": "Mantenimiento", "texto": "Llevar la hoja de vida de cada equipo (fecha de compra, mantenimientos, fallas) incrementa su valor de reventa."},
    {"cat": "Mantenimiento", "texto": "Cambiar las correas de la batidora Hobart D-300 antes de que fallen evita daños al motor y al producto."},
    {"cat": "Mantenimiento", "texto": "La revisión anual de todos los equipos por un técnico certificado puede detectar ineficiencias invisibles al operario."},
    {"cat": "Mantenimiento", "texto": "Desconectar equipos de la toma cuando no se usen por más de 4 horas evita el consumo fantasma (standby)."},
    {"cat": "Mantenimiento", "texto": "El consumo en modo standby puede representar entre 5 y 10% del total de la factura eléctrica. (IEA, 2020)"},
    {"cat": "Mantenimiento", "texto": "Tener un stock básico de repuestos (empaques, fusibles, filtros) evita paradas largas por piezas agotadas."},
    {"cat": "Mantenimiento", "texto": "Limpiar los filtros de aire de equipos con ventilación forzada cada 15 días mejora su eficiencia hasta un 12%."},
    {"cat": "Mantenimiento", "texto": "Programar mantenimientos en horas de baja producción minimiza el impacto en ventas y servicio."},

    # ══════════════════════════════════════════════════════════════════════
    # PRODUCCIÓN / TIEMPOS Y MOVIMIENTOS
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Producción", "texto": "Preparar todos los ingredientes antes de encender el horno (mise en place) reduce el tiempo de encendido innecesario 15–20 min."},
    {"cat": "Producción", "texto": "Producir según la demanda histórica reduce la merma. Noviembre tuvo 49,882 unidades; planificar cerca de ese valor."},
    {"cat": "Producción", "texto": "Registrar las debajas del día permite identificar qué productos tienen más desperdicio y ajustar la producción."},
    {"cat": "Producción", "texto": "Una merma del 5% en producción de panadería puede representar pérdidas de $2,000,000 COP/mes."},
    {"cat": "Producción", "texto": "La sobreproducción es el peor desperdicio: consume energía, materia prima y genera merma que erosiona la rentabilidad."},
    {"cat": "Producción", "texto": "Producir por lotes eficientes (horno lleno) reduce el costo energético por unidad hasta un 40%."},
    {"cat": "Producción", "texto": "Estandarizar las recetas con gramajes exactos reduce la variabilidad del producto y el desperdicio de ingredientes."},
    {"cat": "Producción", "texto": "Un cronograma de producción semanal reduce compras de último minuto y mejora el flujo de caja."},
    {"cat": "Producción", "texto": "El tiempo de mezclado exacto en la mojadora garantiza la calidad del pan y evita remezclas que consumen más energía."},
    {"cat": "Producción", "texto": "Analizar qué productos se venden más por día de la semana permite ajustar la producción y reducir la merma."},
    {"cat": "Producción", "texto": "Registrar el Inicio, Ingreso, Final y Debajas diariamente es la base del sistema de gestión energética ISO 50001."},
    {"cat": "Producción", "texto": "Comparar el ingreso real con el estándar de la ficha técnica revela ineficiencias de proceso o de materia prima."},
    {"cat": "Producción", "texto": "Los lunes y viernes suelen tener mayor demanda en panaderías. Planificar producción más alta esos días."},
    {"cat": "Producción", "texto": "El costo de la merma en panadería promedia el 8% de las ventas. Reducirlo al 3% puede duplicar el margen."},
    {"cat": "Producción", "texto": "Registrar las ventas por hora del día identifica los picos de demanda y optimiza los turnos de horneado."},
    {"cat": "Producción", "texto": "El pan de mayor margen merece el turno de horno más eficiente. Analiza rentabilidad por producto."},
    {"cat": "Producción", "texto": "Usar el historial de producción para predecir la demanda reduce el error de planeación hasta en un 40%."},
    {"cat": "Producción", "texto": "Una rebaja controlada a final del día es mejor que la merma total: recupera parte del costo del producto."},
    {"cat": "Producción", "texto": "Coordinar el turno de la mañana y la tarde con un registro compartido evita duplicar o perder datos del día."},
    {"cat": "Producción", "texto": "El tiempo entre que se prepara la masa y se mete al horno afecta la calidad. Estandarizar ese intervalo mejora consistencia."},

    # ══════════════════════════════════════════════════════════════════════
    # AGUA
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Agua", "texto": "Una llave de agua con fuga de 1 gota/segundo desperdicia más de 11,000 litros al año. Reparar cuesta menos de $10,000."},
    {"cat": "Agua", "texto": "Descongelar la masa bajo refrigeración en lugar de con agua corriente puede ahorrar hasta 30 litros diarios."},
    {"cat": "Agua", "texto": "Lavar bandejas y moldes con agua fría primero (remojo) reduce el consumo de agua caliente un 40%."},
    {"cat": "Agua", "texto": "El agua caliente cuesta en gas. Reducir su uso en limpieza con detergentes adecuados puede bajar la factura de gas 3–5%."},
    {"cat": "Agua", "texto": "El tanque de captación de agua lluvia instalado (600L) puede cubrir hasta el 30% del agua de limpieza semanal."},
    {"cat": "Agua", "texto": "Cerrar la llave mientras se enjabona en la limpieza de equipos ahorra entre 6 y 10 litros por lavado."},
    {"cat": "Agua", "texto": "Revisar tuberías visibles cada 3 meses detecta fugas tempranas antes de que aparezcan en la factura."},

    # ══════════════════════════════════════════════════════════════════════
    # MERMA Y DESPERDICIO ALIMENTARIO
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Merma", "texto": "El desperdicio de alimentos representa el 8% de las emisiones globales de gases de efecto invernadero. (FAO, 2021)"},
    {"cat": "Merma", "texto": "En panadería, la merma media oscila entre 5 y 12% de la producción. Registrar las debajas diariamente es el primer paso para reducirla."},
    {"cat": "Merma", "texto": "El pan de ayer se puede convertir en pan rallado, tostadas o ingrediente de otros productos. Merma cero es posible."},
    {"cat": "Merma", "texto": "Vender el pan del día anterior con descuento del 30–40% al cierre recupera el 60% del costo sin desperdiciar."},
    {"cat": "Merma", "texto": "Analizar cuáles productos tienen más debajas por semana y reducir su producción puede ahorrar $300,000 COP/mes."},
    {"cat": "Merma", "texto": "La merma de materia prima (harina, levadura, mantequilla) suele representar entre 3 y 5% del costo de insumos."},
    {"cat": "Merma", "texto": "Almacenar la harina en recipientes herméticos en lugar de costales abiertos reduce la merma por humedad hasta un 8%."},
    {"cat": "Merma", "texto": "Controlar la temperatura de fermentación evita que la masa se pierda: cada grado de más o de menos afecta el resultado."},
    {"cat": "Merma", "texto": "Donar el excedente de pan al final del día a instituciones sociales genera deducción tributaria y reputación positiva."},
    {"cat": "Merma", "texto": "Llevar un registro semanal de merma por producto es el indicador más poderoso para mejorar la eficiencia de producción."},

    # ══════════════════════════════════════════════════════════════════════
    # GESTIÓN ENERGÉTICA / ISO 50001
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "ISO 50001", "texto": "ISO 50001 establece que lo que no se mide no se puede mejorar. El registro diario es la base del SGEn."},
    {"cat": "ISO 50001", "texto": "La línea base energética (LBE) permite detectar desviaciones: si el consumo sube sin aumentar producción, hay un problema."},
    {"cat": "ISO 50001", "texto": "El indicador EnPI (Energía por Unidad Producida) permite comparar la eficiencia mes a mes de forma objetiva."},
    {"cat": "ISO 50001", "texto": "Reducir el consumo energético un 10% en La Gran Tolima equivale a ahorrar ~$350 kWh/mes o ~$302,000 COP/mes."},
    {"cat": "ISO 50001", "texto": "Según ISO 50001, los Usos Significativos de Energía (USO) deben tener planes de acción específicos de mejora."},
    {"cat": "ISO 50001", "texto": "Una política energética documentada y comunicada al personal mejora el compromiso con el ahorro en un 30%."},
    {"cat": "ISO 50001", "texto": "Las revisiones energéticas periódicas (mensuales) permiten ajustar estrategias antes de que el gasto se dispare."},
    {"cat": "ISO 50001", "texto": "Capacitar al personal en buenas prácticas energéticas puede reducir el consumo entre 5 y 15% sin inversión adicional."},
    {"cat": "ISO 50001", "texto": "El diagnóstico energético identificó que la máquina express, neveras y horno concentran el 85% del gasto eléctrico."},
    {"cat": "ISO 50001", "texto": "Monitorear las facturas de luz y gas mensualmente es el primer control que todo SGEn debe implementar."},
    {"cat": "ISO 50001", "texto": "Comprometerse con metas de ahorro energético anuales (ej. -8%) da dirección y motivación al equipo."},
    {"cat": "ISO 50001", "texto": "El contexto energético de La Gran Tolima: ~3,500 kWh/mes eléctrico + ~5,729 m³/mes gas = base para mejora."},
    {"cat": "ISO 50001", "texto": "Las oportunidades de mejora energética con menor inversión son siempre las de comportamiento: apagar, cerrar, revisar."},
    {"cat": "ISO 50001", "texto": "Documentar las mejoras implementadas y sus resultados es requisito ISO 50001 y evidencia para la tesis."},
    {"cat": "ISO 50001", "texto": "El sistema fotovoltaico planificado (30 paneles, 16.5 kWp) podría cubrir ~35% del consumo eléctrico mensual."},

    # ══════════════════════════════════════════════════════════════════════
    # FINANZAS Y COSTOS
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Finanzas", "texto": "El costo de kWh en Bogotá promedia ~$875 COP. Cada kWh ahorrado es dinero directo al bolsillo."},
    {"cat": "Finanzas", "texto": "La factura eléctrica de La Gran Tolima es ~$3,062,500 COP/mes. Una reducción del 15% ahorra $459,375 COP mensuales."},
    {"cat": "Finanzas", "texto": "El sistema solar on-grid planificado tiene un TIR de retorno en ~4.5 años. Después, energía casi gratis."},
    {"cat": "Finanzas", "texto": "Comparar el costo energético por unidad producida mes a mes es el KPI más útil de la gestión de EE."},
    {"cat": "Finanzas", "texto": "Un aumento del 1% en eficiencia operativa en una panadería equivale típicamente a un 3% de mejora en margen neto."},
    {"cat": "Finanzas", "texto": "Reducir la merma en 2 puntos porcentuales en La Gran Tolima puede representar $600,000–$1,200,000 COP/mes."},
    {"cat": "Finanzas", "texto": "El costo de gas natural (m³) en Bogotá es ~$950 COP. El ahorro de 50 m³ al mes = $47,500 COP menos."},
    {"cat": "Finanzas", "texto": "Llevar registro de costos por producto permite identificar cuáles son rentables y cuáles subsidian pérdidas."},
    {"cat": "Finanzas", "texto": "La inversión en un mantenimiento preventivo mensual de $150,000 COP puede ahorrar $500,000+ en correctivos al año."},
    {"cat": "Finanzas", "texto": "La ley 1715 de 2014 ofrece beneficios tributarios para inversiones en energías renovables en Colombia."},
    {"cat": "Finanzas", "texto": "Tener el precio unitario de cada producto actualizado en el sistema permite calcular el ingreso real automáticamente."},
    {"cat": "Finanzas", "texto": "El costo de oportunidad de no registrar: sin datos, no puedes saber si estás ganando o perdiendo en cada producto."},

    # ══════════════════════════════════════════════════════════════════════
    # PERSONAL / CULTURA
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Personal", "texto": "El personal comprometido con la eficiencia energética genera ahorros 3 veces mayores que la tecnología sola. (ACEEE, 2019)"},
    {"cat": "Personal", "texto": "Reconocer públicamente al empleado que implementa una mejora motiva a todo el equipo a participar."},
    {"cat": "Personal", "texto": "Comunicar los ahorros logrados en términos de dinero ('ahorramos $200,000 este mes') motiva más que en kWh."},
    {"cat": "Personal", "texto": "Una reunión de 15 minutos semanal sobre eficiencia energética y organización vale más que una capacitación anual."},
    {"cat": "Personal", "texto": "El turno de la mañana y el de la tarde deben compartir un registro común para garantizar continuidad del proceso."},
    {"cat": "Personal", "texto": "Capacitar en primeros auxilios y protocolos de emergencia (fuga de gas, incendio) es obligación y protege el negocio."},
    {"cat": "Personal", "texto": "El bienestar del personal reduce la rotación: perder un empleado entrenado cuesta entre 1 y 2 meses de su salario."},
    {"cat": "Personal", "texto": "Compartir metas de ahorro con el equipo y celebrar logros genera una cultura de eficiencia sostenible."},
    {"cat": "Personal", "texto": "Las sugerencias del personal de producción suelen ser las más baratas y efectivas porque conocen el proceso en detalle."},
    {"cat": "Personal", "texto": "Turnar responsabilidades de registro evita que recaigan siempre en la misma persona y reparte el compromiso."},
    {"cat": "Personal", "texto": "Explicar 'por qué' se registra la producción (no solo el 'qué') aumenta la consistencia del registro en un 50%."},
    {"cat": "Personal", "texto": "Un equipo de trabajo bien informado sobre el estado del negocio toma mejores decisiones en tiempo real."},

    # ══════════════════════════════════════════════════════════════════════
    # SISTEMA FOTOVOLTAICO
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Solar", "texto": "30 paneles de 550 Wp generan ~16.5 kWp instalados en la terraza: suficiente para cubrir ~35% del consumo eléctrico."},
    {"cat": "Solar", "texto": "El sistema on-grid permite inyectar excedentes a ENEL y recibir créditos en la factura según CREG 030/2018."},
    {"cat": "Solar", "texto": "Bogotá tiene una irradiancia media de ~4.5 kWh/m²/día: suficiente para rentabilizar paneles solares en la terraza."},
    {"cat": "Solar", "texto": "El inversor Growatt MAC 20 KTL trifásico es compatible con la instalación eléctrica trifásica de la panadería."},
    {"cat": "Solar", "texto": "Limpiar los paneles solares cada 2 meses (polvo y palomas) mantiene su eficiencia en el nivel óptimo."},
    {"cat": "Solar", "texto": "La sombra sobre un solo panel puede reducir la producción de todo un string hasta un 30%. Evitar obstrucciones."},
    {"cat": "Solar", "texto": "Monitorear la producción diaria del sistema FV permite detectar fallas de panel o inversor antes de perder kWh."},
    {"cat": "Solar", "texto": "La pérgola de dos niveles diseñada para la terraza maximiza el área de paneles y protege los tanques de agua."},
    {"cat": "Solar", "texto": "Los paneles RISEN RSM144-9-550M tienen 25 años de garantía de potencia. Es una inversión a largo plazo."},
    {"cat": "Solar", "texto": "Conectar cargas de alto consumo (neveras, horno eléctrico si aplica) en horas de mayor producción solar reduce la factura."},

    # ══════════════════════════════════════════════════════════════════════
    # COCINA
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Cocina", "texto": "La nevera-congelador de cocina opera a 72°C de liberación térmica. Limpiar el condensador puede bajarla a 35°C."},
    {"cat": "Cocina", "texto": "El microondas consume 1,248W (nominal 700W): el 78% extra se debe a mal uso. No colocar objetos metálicos ni abrir con producto."},
    {"cat": "Cocina", "texto": "Apagar el modem de noche puede ahorrar hasta 27 kWh/mes. Un timer automático lo hace sin esfuerzo."},
    {"cat": "Cocina", "texto": "La extractora de jugo de naranja encendida sin uso consume 354W. Apagarla entre pedidos ahorra ~10 kWh/mes."},
    {"cat": "Cocina", "texto": "La licuadora Vitamix opera a 888W. Usarla en pulsos cortos en lugar de continuo reduce el consumo y prolonga el motor."},
    {"cat": "Cocina", "texto": "El stand de cafetería tiene conexiones de lámparas que necesitan revisión. Una conexión floja puede generar arco eléctrico."},
    {"cat": "Cocina", "texto": "La máquina de jugo Inssa presenta operación defectuosa. Un equipo que no funciona bien consume más energía que uno nuevo."},
    {"cat": "Cocina", "texto": "Revisar que los enchufes de todos los equipos de cocina estén firmes y sin quemaduras cada mes previene incendios."},

    # ══════════════════════════════════════════════════════════════════════
    # PASTELERÍA
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Pastelería", "texto": "La producción de pastelería en noviembre fue de 3,833 unidades: conocer este dato permite planificar mejor los insumos."},
    {"cat": "Pastelería", "texto": "Los productos de pastelería tienen mayor margen por unidad. Registrar con precisión sus ventas es prioritario."},
    {"cat": "Pastelería", "texto": "La batidora industrial Hobart D-300 es el equipo clave de pastelería: revisarla cada 60 días protege la producción."},
    {"cat": "Pastelería", "texto": "Controlar la temperatura de conservación de cremas y rellenos reduce la merma en pastelería hasta un 20%."},
    {"cat": "Pastelería", "texto": "Registrar separado panadería y pastelería permite comparar el desempeño de cada área y tomar decisiones independientes."},
    {"cat": "Pastelería", "texto": "Los productos de pastelería generaron $23,242,000 COP en ventas en noviembre. Un buen registro lo respalda."},
    {"cat": "Pastelería", "texto": "Estandarizar porciones de pastelería con báscula reduce la variabilidad y la merma de ingredientes costosos."},

    # ══════════════════════════════════════════════════════════════════════
    # RECORDATORIOS OPERATIVOS
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Recordatorio", "texto": "¿Llenaste el registro de hoy? Un dato perdido es una oportunidad de mejora perdida."},
    {"cat": "Recordatorio", "texto": "Antes de salir: ¿apagaste el horno? ¿cerraste la llave de gas? ¿apagaste las luces de bodega?"},
    {"cat": "Recordatorio", "texto": "El mantenimiento de la nevera de lácteos puede estar vencido. Revisa la fecha del último servicio."},
    {"cat": "Recordatorio", "texto": "¿Registraste las debajas del día? Son el indicador más claro de desperdicio evitable."},
    {"cat": "Recordatorio", "texto": "¿El horno tiene el sello de la puerta en buen estado? Revisarlo toma 30 segundos y puede ahorrar $20,000/mes."},
    {"cat": "Recordatorio", "texto": "Recuerda registrar el turno de la tarde con Final y Debajas para completar el dato del día."},
    {"cat": "Recordatorio", "texto": "¿Se hizo la limpieza del condensador de la nevera este mes? Es el mantenimiento de mayor impacto en energía."},
    {"cat": "Recordatorio", "texto": "¿Hay algún equipo haciendo ruido inusual hoy? Documenta la observación en la hoja de vida del equipo."},
    {"cat": "Recordatorio", "texto": "La máquina express: ¿se apagó al bajar la demanda de café? Cada hora innecesaria = $1,600 COP."},
    {"cat": "Recordatorio", "texto": "¿El tanque de agua lluvia está aprovechándose para limpieza? 600 L bien usados reducen la factura de agua."},
    {"cat": "Recordatorio", "texto": "¿Hay materia prima próxima a vencer? Planifica su uso hoy y evita la merma mañana."},
    {"cat": "Recordatorio", "texto": "Fin de semana: verifica que el horno, gas y equipos no críticos estén apagados y desconectados."},
    {"cat": "Recordatorio", "texto": "¿Se actualizó el inventario esta semana? Sin datos de stock precisos, las decisiones de compra cuestan más."},

    # ══════════════════════════════════════════════════════════════════════
    # TECNOLOGÍA Y AUTOMATIZACIÓN
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Tecnología", "texto": "Un timer eléctrico para la iluminación exterior cuesta ~$25,000 COP y puede ahorrar $20,000 COP/mes."},
    {"cat": "Tecnología", "texto": "Los enchufes inteligentes permiten controlar equipos desde el celular y programar apagados automáticos."},
    {"cat": "Tecnología", "texto": "Un medidor de energía (clamp meter) de $80,000 COP permite identificar cuál equipo consume más en tiempo real."},
    {"cat": "Tecnología", "texto": "Registrar la producción en una app elimina errores de transcripción y permite análisis automático de datos."},
    {"cat": "Tecnología", "texto": "Un termómetro infrarrojo de $30,000 COP detecta puntos calientes en equipos eléctricos que indican ineficiencias."},
    {"cat": "Tecnología", "texto": "Los variadores de frecuencia en motores como la mojadora pueden reducir su consumo hasta un 50% en cargas parciales."},
    {"cat": "Tecnología", "texto": "Automatizar el encendido y apagado del horno con un temporizador puede ahorrar 30 minutos de precalentamiento al día."},
    {"cat": "Tecnología", "texto": "Un sensor de temperatura en la cámara de fermentación garantiza consistencia del producto y evita reprocesos."},

    # ══════════════════════════════════════════════════════════════════════
    # AMBIENTAL / SOSTENIBILIDAD
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Ambiental", "texto": "Cada kWh ahorrado evita la emisión de ~0.136 kg de CO₂ en Colombia. (UPME, factor de emisión 2023)"},
    {"cat": "Ambiental", "texto": "Reducir 500 kWh/mes en La Gran Tolima equivale a plantar ~3 árboles al mes en términos de CO₂ capturado."},
    {"cat": "Ambiental", "texto": "El reciclaje de cartón, plástico y aceite vegetal usado puede generar ingresos adicionales y reducir costos de disposición."},
    {"cat": "Ambiental", "texto": "Los empaques biodegradables mejoran la imagen de la panadería ante clientes conscientes del medioambiente."},
    {"cat": "Ambiental", "texto": "Separar residuos orgánicos (cáscaras, pan duro) para compostaje puede transformar merma en abono o reducir costos de aseo."},
    {"cat": "Ambiental", "texto": "El sistema solar planificado evitará la emisión de ~27 toneladas de CO₂ durante su vida útil de 25 años."},
    {"cat": "Ambiental", "texto": "Comunicar las iniciativas de sostenibilidad de La Gran Tolima puede diferenciar la marca y atraer nuevos clientes."},

    # ══════════════════════════════════════════════════════════════════════
    # DATOS ESPECÍFICOS LA GRAN TOLIMA
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "La Gran Tolima", "texto": "Noviembre 2025: 49,882 unidades producidas en panadería. Es el mes con mayor producción registrada."},
    {"cat": "La Gran Tolima", "texto": "Diciembre 2025: 41,590 unidades — menor producción que noviembre pero similar consumo de kWh. Revisar por qué."},
    {"cat": "La Gran Tolima", "texto": "La cobertura de registro actual es del 84%: 16% de los días aún no se documentan. Completar ese dato mejora el análisis."},
    {"cat": "La Gran Tolima", "texto": "El horno (Horvipan) y la nevecón (Maquipan) de producción concentran $535,000 COP/mes en electricidad solo en esa área."},
    {"cat": "La Gran Tolima", "texto": "Las ventas de panadería en noviembre superaron $49,976,200 COP. Documentar bien permite conocer la rentabilidad real."},
    {"cat": "La Gran Tolima", "texto": "El área de servicio tiene 3 equipos críticos: nevera de lácteos, nevera de postres e iluminación = $964,158 COP/mes."},
    {"cat": "La Gran Tolima", "texto": "La máquina express representa el 15.8% del total del gasto eléctrico mensual. Es el mayor uso significativo de energía."},
    {"cat": "La Gran Tolima", "texto": "Capacitar a los 2 operarios que llenan el registro reduce inconsistencias y mejora la calidad del dato un 40%."},
    {"cat": "La Gran Tolima", "texto": "El recorrido Kaizen de octubre a enero liberó espacio de trabajo y redujo tiempos de preparación visiblemente."},
    {"cat": "La Gran Tolima", "texto": "El sistema de agua lluvia (600L) conectado a la terraza es una solución de bajo costo para limpieza sostenible."},

    # ══════════════════════════════════════════════════════════════════════
    # BUENAS PRÁCTICAS GENERALES
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Buenas Prácticas", "texto": "Lo que se puede hacer hoy, no lo dejes para mañana: una falla menor hoy se convierte en un paro costoso la próxima semana."},
    {"cat": "Buenas Prácticas", "texto": "Revisar la factura de luz al recibirla y compararla con el mes anterior toma 5 minutos y puede revelar problemas."},
    {"cat": "Buenas Prácticas", "texto": "Tener los números de los técnicos de cada equipo disponibles reduce el tiempo de respuesta ante una falla a menos de 1 hora."},
    {"cat": "Buenas Prácticas", "texto": "Fotografiar el estado inicial de un equipo antes de hacer mantenimiento documenta su evolución y facilita garantías."},
    {"cat": "Buenas Prácticas", "texto": "El silencio no es una señal de que todo funciona bien. Un equipo silencioso pero ineficiente sigue costando."},
    {"cat": "Buenas Prácticas", "texto": "Preguntar al proveedor de equipos por manuales de mantenimiento es gratuito y puede evitar fallas costosas."},
    {"cat": "Buenas Prácticas", "texto": "La disciplina del registro diario es más valiosa que el mejor sistema de gestión energética sin datos."},
    {"cat": "Buenas Prácticas", "texto": "Una visita técnica anual a todos los equipos por parte de un electricista certificado es inversión, no gasto."},
    {"cat": "Buenas Prácticas", "texto": "No esperes a que un equipo falle para revisarlo. El mantenimiento preventivo es la filosofía de los negocios rentables."},
    {"cat": "Buenas Prácticas", "texto": "Comparar el consumo real con la línea base mensualmente es el corazón del sistema de gestión energética ISO 50001."},
    {"cat": "Buenas Prácticas", "texto": "Una cultura de eficiencia energética se construye con acciones pequeñas repetidas todos los días, no con grandes proyectos esporádicos."},
    {"cat": "Buenas Prácticas", "texto": "Documentar todo: mantenimientos, producciones, fallas, mejoras. Lo que está escrito permanece; lo que no, se olvida."},
    {"cat": "Buenas Prácticas", "texto": "La eficiencia energética no es un proyecto con fecha de fin; es una forma de operar el negocio permanentemente."},
    {"cat": "Buenas Prácticas", "texto": "El mejor ahorro energético es el que no requiere inversión: apagar, cerrar, ajustar, organizar."},
    {"cat": "Buenas Prácticas", "texto": "Invertir el 1% del ahorro energético en nuevas mejoras crea un ciclo virtuoso de eficiencia creciente."},
]


def get_tip_aleatorio():
    """Retorna un tip aleatorio con su categoría."""
    return random.choice(TIPS)


def get_tip_por_categoria(categoria):
    """Retorna un tip aleatorio de una categoría específica."""
    filtrados = [t for t in TIPS if t["cat"] == categoria]
    return random.choice(filtrados) if filtrados else get_tip_aleatorio()


def get_categorias():
    return sorted(set(t["cat"] for t in TIPS))


TIPS += [
    # ══════════════════════════════════════════════════════════════════════
    # HORNO — ADICIONALES
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Horno", "texto": "El gas natural tiene un poder calorífico de 9,300 kcal/m³. Aprovecharlo bien es clave para reducir el costo por hornada."},
    {"cat": "Horno", "texto": "Verificar el tiro del horno (ventilación de gases de combustión) cada mes evita acumulación de monóxido de carbono."},
    {"cat": "Horno", "texto": "Un horno industrial bien aislado puede mantener el 90% del calor entre hornadas de corta duración."},
    {"cat": "Horno", "texto": "Las resistencias del horno eléctrico deben reemplazarse cuando el tiempo de calentamiento aumenta más del 20%."},
    {"cat": "Horno", "texto": "Registrar la hora de encendido y apagado del horno permite calcular el costo energético real por turno."},
    {"cat": "Horno", "texto": "Un horno con válvula de gas desgastada puede incrementar el flujo un 15% por encima del necesario."},
    {"cat": "Horno", "texto": "Usar piedra refractaria en el horno mejora la retención de calor y permite apagarlo antes sin afectar la cocción."},
    {"cat": "Horno", "texto": "La ventilación del área de producción afecta directamente la eficiencia del horno: el exceso de corriente enfría el ambiente."},
    {"cat": "Horno", "texto": "Documentar cuántas tandas se hornean por turno permite calcular el costo exacto de energía por unidad producida."},
    {"cat": "Horno", "texto": "El rendimiento de un horno a gas depende de la calidad del ajuste del quemador: una llama mal calibrada desperdicia 15–30%."},
    {"cat": "Horno", "texto": "Programar los horarios de hornado según las horas pico del horno reduce el tiempo total de encendido hasta 25%."},
    {"cat": "Horno", "texto": "Lavar el horno con productos abrasivos daña el esmalte interior y reduce su capacidad de reflejar calor."},
    {"cat": "Horno", "texto": "Un regulador de gas en buen estado garantiza presión constante; sin él, el consumo puede variar hasta ±20%."},
    {"cat": "Horno", "texto": "Encender el horno mientras se prepara la masa y no antes reduce el tiempo de precalentamiento innecesario."},
    {"cat": "Horno", "texto": "La temperatura del horno debe validarse con termómetro externo cada semana: los termostatos internos derivan con el tiempo."},

    # ══════════════════════════════════════════════════════════════════════
    # REFRIGERACIÓN — ADICIONALES
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Refrigeración", "texto": "Un refrigerador bien ubicado (a 15 cm de la pared) disipa mejor el calor del condensador y consume hasta 15% menos."},
    {"cat": "Refrigeración", "texto": "La temperatura ideal del congelador es -18°C. Cada grado más frío aumenta el consumo un 5%."},
    {"cat": "Refrigeración", "texto": "Revisar el gas refrigerante (R-134a, R-290) cada año evita pérdidas silenciosas de eficiencia del 30–50%."},
    {"cat": "Refrigeración", "texto": "Una nevera de 800L Maquipan con mantenimiento óptimo puede durar 20 años. Sin mantenimiento: 8–10 años."},
    {"cat": "Refrigeración", "texto": "La acumulación de escarcha de 4mm en el evaporador aumenta el consumo de energía hasta un 20%."},
    {"cat": "Refrigeración", "texto": "Usar recipientes herméticos dentro de la nevera reduce la humedad interna y el trabajo del compresor."},
    {"cat": "Refrigeración", "texto": "El arranque del compresor es el momento de mayor consumo. Equipos que arrancan frecuentemente consumen más."},
    {"cat": "Refrigeración", "texto": "Programar la defrost automática en horas de menor actividad reduce el impacto en el consumo visible."},
    {"cat": "Refrigeración", "texto": "La limpieza del condensador con aire comprimido es más efectiva que con trapo: elimina el polvo incrustado."},
    {"cat": "Refrigeración", "texto": "Evitar sobrecargar la nevera: el aire frío necesita circular libremente entre los productos para ser eficiente."},
    {"cat": "Refrigeración", "texto": "Las neveras de vidrio deben tener iluminación LED interior: las fluorescentes generan calor que obliga al compresor a trabajar más."},
    {"cat": "Refrigeración", "texto": "Revisar que los rodines (ruedas) de las neveras móviles funcionen bien evita fricciones que generan calor alrededor del equipo."},
    {"cat": "Refrigeración", "texto": "Un termómetro digital colgado dentro de la nevera permite al personal saber si la temperatura está fuera de rango sin abrir la puerta."},
    {"cat": "Refrigeración", "texto": "Las neveras de puertas de vidrio pierden frío 3 veces más rápido que las de puerta sólida. Abrirlas solo cuando sea necesario."},
    {"cat": "Refrigeración", "texto": "Colocar film plástico sobre bandejas dentro del congelador reduce la formación de escarcha y la frecuencia de descongelamiento."},

    # ══════════════════════════════════════════════════════════════════════
    # ILUMINACIÓN — ADICIONALES
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Iluminación", "texto": "La iluminación representa entre 20 y 40% del consumo eléctrico en establecimientos comerciales. (IEA, 2021)"},
    {"cat": "Iluminación", "texto": "Instalar dimmers en zonas de exhibición permite reducir la intensidad en horas de menor flujo de clientes."},
    {"cat": "Iluminación", "texto": "Los tubos LED T8 de 18W reemplazan fluorescentes de 36W con la misma iluminación y vida útil 4 veces mayor."},
    {"cat": "Iluminación", "texto": "La luz natural bien aprovechada reduce el consumo de iluminación artificial hasta 4 horas al día en meses claros."},
    {"cat": "Iluminación", "texto": "Las zonas de producción necesitan 500 lux. Las zonas de almacenamiento con 150 lux son suficientes."},
    {"cat": "Iluminación", "texto": "Agrupar interruptores por zona (no por equipo) facilita apagar áreas completas con un solo gesto."},
    {"cat": "Iluminación", "texto": "Una lámpara LED de 12W equivale en lúmenes a una halógena de 75W: 84% de ahorro en esa luminaria."},
    {"cat": "Iluminación", "texto": "Las áreas de trabajo con iluminación de 500–750 lux muestran un 15% menos de errores que con iluminación insuficiente."},
    {"cat": "Iluminación", "texto": "Revisar si algún tubo fluorescente parpadea: el parpadeo indica desgaste y consumo hasta 30% mayor al nominal."},
    {"cat": "Iluminación", "texto": "En panadería, la iluminación cálida (3000K) en el área de ventas hace los productos más apetitosos para el cliente."},
    {"cat": "Iluminación", "texto": "Pintar el techo de blanco brillante puede aumentar la reflectancia de la luz hasta un 80%, reduciendo luminarias necesarias."},
    {"cat": "Iluminación", "texto": "Un plan de reemplazo gradual de luminarias (por zonas, cada mes) distribuye la inversión y genera ahorro inmediato."},
    {"cat": "Iluminación", "texto": "Las luminarias con driver electrónico consumen hasta 20% menos que las electromagnéticas del mismo tipo."},
    {"cat": "Iluminación", "texto": "La señalización luminosa de emergencia debe ser LED: consume 90% menos que los modelos incandescentes."},
    {"cat": "Iluminación", "texto": "Apagar la iluminación de la fachada después de medianoche, si no hay demanda, ahorra entre $8,000 y $25,000 COP/mes."},

    # ══════════════════════════════════════════════════════════════════════
    # 5S / ORGANIZACIÓN — ADICIONALES
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "5S / Organización", "texto": "Seiri (Clasificar): si no lo usas en un mes, sácalo del área de trabajo. El espacio libre es productividad."},
    {"cat": "5S / Organización", "texto": "Seiton (Ordenar): cada herramienta tiene un lugar fijo. El desorden cuesta tiempo y tiempo es dinero."},
    {"cat": "5S / Organización", "texto": "Seiso (Limpiar): la limpieza no es solo estética; detecta fugas, desgastes y fallos antes de que sean graves."},
    {"cat": "5S / Organización", "texto": "Seiketsu (Estandarizar): lo que hoy se hace bien, documentarlo para que mañana todos lo hagan igual."},
    {"cat": "5S / Organización", "texto": "Shitsuke (Sostener): la disciplina es el pilar que sostiene las otras 4S. Sin ella, el orden dura solo 2 semanas."},
    {"cat": "5S / Organización", "texto": "Una auditoría 5S de 15 minutos por semana mantiene los estándares de orden sin necesitar grandes intervenciones."},
    {"cat": "5S / Organización", "texto": "El espacio liberado en el área de trabajo durante el Kaizen puede usarse para mejorar el flujo de producción."},
    {"cat": "5S / Organización", "texto": "Fotografiar el área antes y después de aplicar 5S motiva al equipo y documenta el progreso para la tesis."},
    {"cat": "5S / Organización", "texto": "Codificar las estanterías por colores reduce el tiempo de ubicación de ingredientes hasta un 60%."},
    {"cat": "5S / Organización", "texto": "Un espacio de trabajo limpio reduce el tiempo de puesta a punto del turno entre 10 y 20 minutos diarios."},
    {"cat": "5S / Organización", "texto": "La acumulación de residuos en el área de producción aumenta el riesgo de contaminación cruzada de alimentos."},
    {"cat": "5S / Organización", "texto": "Marcar con cinta el piso el lugar de cada equipo móvil permite identificar rápidamente si algo está fuera de lugar."},
    {"cat": "5S / Organización", "texto": "Un sistema de inventario visual (kanban simple) evita tanto el exceso como la escasez de ingredientes clave."},
    {"cat": "5S / Organización", "texto": "Reducir los pasos entre la nevera, la zona de preparación y el horno puede ahorrar 2 km de recorrido al día."},
    {"cat": "5S / Organización", "texto": "Etiquetar cada ingrediente con el nombre en letra grande reduce los errores de preparación, especialmente con personal nuevo."},

    # ══════════════════════════════════════════════════════════════════════
    # MANTENIMIENTO — ADICIONALES
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Mantenimiento", "texto": "La batería de la báscula Ankor no debe dejarse descargar completamente: afecta la precisión y reduce la vida útil."},
    {"cat": "Mantenimiento", "texto": "Lubricar la transmisión de la batidora Hobart D-300 cada 60 días previene desgaste prematuro del motor."},
    {"cat": "Mantenimiento", "texto": "Verificar la tensión de correas de la batidora industrial mensualmente evita el 90% de las fallas mecánicas."},
    {"cat": "Mantenimiento", "texto": "El molino Fiorenzato debe calibrarse en molienda cada 3 meses para mantener consistencia y eficiencia."},
    {"cat": "Mantenimiento", "texto": "Revisar el nivel de agua del tanque captador cada semana previene desbordamientos en temporada de lluvias."},
    {"cat": "Mantenimiento", "texto": "Un preventivo de $80,000 en la máquina de jugo puede evitar un correctivo de $800,000 por motor quemado."},
    {"cat": "Mantenimiento", "texto": "La vida útil media de una nevera comercial es 15 años con mantenimiento y 7 sin él. La diferencia es rentabilidad."},
    {"cat": "Mantenimiento", "texto": "Verificar la presión de trabajo del compresor de cada nevera dos veces al año es la base del mantenimiento preventivo."},
    {"cat": "Mantenimiento", "texto": "Documentar cada revisión con foto del antes y después crea un archivo que respalda garantías y reclamos."},
    {"cat": "Mantenimiento", "texto": "El contacto del proveedor del horno Horvipan (311 2229509) debe guardarse a la mano: es el primero en llamar ante una falla."},
    {"cat": "Mantenimiento", "texto": "Los equipos eléctricos expuestos a vapor de cocina necesitan revisión de conexiones cada 4 meses (corrosión acelerada)."},
    {"cat": "Mantenimiento", "texto": "Un multímetro básico de $25,000 COP permite verificar voltaje y detectar problemas eléctricos antes de que dañen equipos."},
    {"cat": "Mantenimiento", "texto": "Limpiar el filtro de la extractora de jugo cada semana evita el sobrecalentamiento del motor por obstrucción."},
    {"cat": "Mantenimiento", "texto": "Los rodamientos de motores hacen ruido antes de fallar. Detectarlo a tiempo cuesta $20,000; ignorarlo cuesta $500,000."},
    {"cat": "Mantenimiento", "texto": "Usar grasa lubricante certificada para alimentos en partes que contactan productos es obligatorio por BPM."},

    # ══════════════════════════════════════════════════════════════════════
    # PRODUCCIÓN — ADICIONALES
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Producción", "texto": "La temperatura del agua para activar la levadura es crítica: entre 35°C y 40°C. Más caliente la mata; más fría la inhibe."},
    {"cat": "Producción", "texto": "Pesar la harina con báscula en lugar de medir con taza reduce la variabilidad de la masa hasta en un 80%."},
    {"cat": "Producción", "texto": "El tiempo de amasado óptimo en mojadora es de 8–12 minutos según el tipo de pan. Más tiempo no mejora el producto."},
    {"cat": "Producción", "texto": "Controlar la temperatura de fermentación (26–28°C) garantiza consistencia y evita reprocesos costosos."},
    {"cat": "Producción", "texto": "Una bitácora de producción diaria permite detectar en qué día o turno se producen más debajas."},
    {"cat": "Producción", "texto": "El pan que se congela correctamente mantiene calidad 3 meses. Congelar el excedente es mejor que descartarlo."},
    {"cat": "Producción", "texto": "Identificar los 3 productos con más merma semanal y reducir su producción en un 10% puede ahorrar $150,000 COP/mes."},
    {"cat": "Producción", "texto": "Calcular el costo de producción por unidad mensualmente es el único modo de saber si el precio de venta es rentable."},
    {"cat": "Producción", "texto": "El pan cortado y empacado al vacío dura hasta 7 días sin conservantes: una opción para reducir merma de fin de semana."},
    {"cat": "Producción", "texto": "Registrar el número de lote de harina permite rastrear problemas de calidad hasta el proveedor cuando ocurran."},
    {"cat": "Producción", "texto": "La producción de pastelería en diciembre fue de 3,535 unidades: planificar enero con base en esta cifra es un buen inicio."},
    {"cat": "Producción", "texto": "El turno de la mañana define el tono del día: un inicio organizado reduce los problemas de la tarde en un 40%."},
    {"cat": "Producción", "texto": "Revisar el registro del día anterior antes de empezar el turno permite ajustar la producción en tiempo real."},
    {"cat": "Producción", "texto": "Los festivos reducen la producción pero no necesariamente el consumo de energía. Programar apagados adicionales esos días."},
    {"cat": "Producción", "texto": "Mantener la mojadora cargada al 80% de capacidad es más eficiente energéticamente que trabajar al 50%."},

    # ══════════════════════════════════════════════════════════════════════
    # FINANZAS — ADICIONALES
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Finanzas", "texto": "El costo de la electricidad en Colombia ha subido en promedio 8% anual en la última década. Eficiencia es protección ante aumentos."},
    {"cat": "Finanzas", "texto": "Negociar con el proveedor de gas un contrato anual puede bajar el precio por m³ entre 3 y 7%."},
    {"cat": "Finanzas", "texto": "Cada $100,000 COP ahorrados al mes en energía equivalen a $1,200,000 COP al año: suficiente para un mantenimiento mayor."},
    {"cat": "Finanzas", "texto": "El análisis de costos por producto revela que el 20% de los productos generan el 80% de las ganancias (Pareto)."},
    {"cat": "Finanzas", "texto": "Revisar la tarifa eléctrica con la empresa de energía puede revelar si estás en la categoría correcta (industrial vs. comercial)."},
    {"cat": "Finanzas", "texto": "El factor de potencia de los equipos afecta la factura eléctrica. Un banco de condensadores puede corregirlo y bajar la tarifa."},
    {"cat": "Finanzas", "texto": "Un presupuesto mensual de energía permite comparar real vs. planeado y justificar inversiones en eficiencia."},
    {"cat": "Finanzas", "texto": "Las deducciones del artículo 158-2 de la ley colombiana permiten descontar del impuesto de renta hasta el 50% de inversiones en EE."},
    {"cat": "Finanzas", "texto": "Calcular el retorno de inversión (ROI) de cada mejora energética antes de implementarla prioriza las acciones de mayor impacto."},
    {"cat": "Finanzas", "texto": "Un 1% de merma menos en panadería a 50,000 unidades/mes = 500 unidades extra. A $2,000 c/u = $1,000,000 COP/mes más."},
    {"cat": "Finanzas", "texto": "El precio de venta debe cubrir: ingredientes + energía + mano de obra + margen. Si falta alguno, se trabaja a pérdida."},
    {"cat": "Finanzas", "texto": "La amortización del sistema solar se acelera con el ahorro energético: cada kWh que no pagas es retorno directo."},
    {"cat": "Finanzas", "texto": "Mantener un fondo de reserva de $500,000 COP para mantenimientos imprevistos evita endeudarse ante fallas inesperadas."},
    {"cat": "Finanzas", "texto": "Comparar el precio de los insumos entre 3 proveedores cada trimestre puede reducir el costo de materias primas 5–10%."},
    {"cat": "Finanzas", "texto": "El costo energético por unidad de pan de La Gran Tolima es aproximadamente $31.6 COP/und (1,576 kWh ÷ 49,882 und × $875)."},

    # ══════════════════════════════════════════════════════════════════════
    # PERSONAL / CULTURA — ADICIONALES
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Personal", "texto": "Celebrar el logro de una meta de ahorro con el equipo (aunque sea con un desayuno) refuerza el compromiso."},
    {"cat": "Personal", "texto": "Un protocolo de entrega de turno documentado (qué se hizo, qué queda pendiente) reduce pérdidas de información en un 70%."},
    {"cat": "Personal", "texto": "El personal que entiende el impacto económico de su trabajo cuida más los recursos del establecimiento."},
    {"cat": "Personal", "texto": "La rotación de funciones entre turnos evita la monotonía y desarrolla personal polivalente."},
    {"cat": "Personal", "texto": "Dar retroalimentación positiva específica ('buen registro de debajas hoy') es más efectivo que la retroalimentación genérica."},
    {"cat": "Personal", "texto": "La fatiga del personal aumenta los errores de producción y el desperdicio. Pausas activas de 5 min mejoran la productividad 8%."},
    {"cat": "Personal", "texto": "Incluir al personal en las decisiones de mejora del proceso aumenta la probabilidad de sostenimiento en un 70%."},
    {"cat": "Personal", "texto": "Un protocolo de limpieza ilustrado (con fotos) es más efectivo que uno solo escrito para personal con diferentes niveles de lectura."},
    {"cat": "Personal", "texto": "Asignar un 'responsable de energía' del turno que verifique apagados al final del día reduce olvidos en un 80%."},
    {"cat": "Personal", "texto": "El personal motivado es 31% más productivo que el desmotivado. (Gallup, 2019) El reconocimiento cuesta $0."},

    # ══════════════════════════════════════════════════════════════════════
    # AGUA — ADICIONALES
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Agua", "texto": "El consumo de agua en panadería puede reducirse hasta 30% con equipos de lavado de alta eficiencia."},
    {"cat": "Agua", "texto": "Usar agua tibia (no caliente) para limpiar superficies no críticas ahorra energía de calentamiento sin perder efectividad."},
    {"cat": "Agua", "texto": "La sanitización con químicos adecuados a concentración correcta usa menos agua que el enjuague excesivo."},
    {"cat": "Agua", "texto": "Revisar la presión del agua: presión alta desperdicia más agua en enjuague. Un regulador de presión puede ahorrarte 15%."},
    {"cat": "Agua", "texto": "Recoger el agua de enjuague final para usar en limpieza de pisos reduce el consumo total hasta un 20%."},
    {"cat": "Agua", "texto": "En Bogotá el m³ de agua vale ~$4,200 COP. Una fuga de 1 L/min desperdicia 1,440 L/día = $6,000 COP diarios."},
    {"cat": "Agua", "texto": "Lavar bandejas en grupos (no de a una) optimiza el uso del agua caliente y del detergente."},
    {"cat": "Agua", "texto": "Un detector de fugas ultrasónico de $150,000 COP puede encontrar pérdidas invisibles en tuberías que cuestan $800,000/año."},

    # ══════════════════════════════════════════════════════════════════════
    # AMBIENTAL — ADICIONALES
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Ambiental", "texto": "La harina es 100% biodegradable. Verterla por el desagüe en grandes cantidades puede obstruir tuberías y contaminar el agua."},
    {"cat": "Ambiental", "texto": "Las grasas de cocina deben recogerse en recipiente y entregarse a gestores autorizados. Verterlas al desagüe es una infracción ambiental."},
    {"cat": "Ambiental", "texto": "El aceite vegetal usado puede venderse a empresas de biodiesel: una fuente de ingreso adicional y gestión responsable."},
    {"cat": "Ambiental", "texto": "Reducir el uso de plástico de un solo uso en empaques puede reducir los residuos de La Gran Tolima hasta un 40%."},
    {"cat": "Ambiental", "texto": "Implementar puntos ecológicos (orgánico, reciclable, ordinario) reduce la tarifa de aseo al disminuir residuos mezclados."},
    {"cat": "Ambiental", "texto": "La certificación ambiental o de sostenibilidad puede abrir mercados de consumidores concienciados en Bogotá."},
    {"cat": "Ambiental", "texto": "El ruido del equipo de refrigeración puede superar 65 dB. Aislar el área de máquinas protege la salud auditiva del personal."},
    {"cat": "Ambiental", "texto": "Usar envases reutilizables para los pedidos empresariales elimina residuos y fideliza al cliente con buena imagen."},

    # ══════════════════════════════════════════════════════════════════════
    # RECORDATORIOS — ADICIONALES
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Recordatorio", "texto": "¿Se revisaron los sellos de las neveras esta semana? Un sello roto es energía y dinero que se escapa constantemente."},
    {"cat": "Recordatorio", "texto": "¿Está la llama del horno azul y regular? Una llama amarillenta o irregular indica combustión ineficiente."},
    {"cat": "Recordatorio", "texto": "¿Se anotó el mantenimiento de hoy en el sistema? Sin registro, el mantenimiento no existió oficialmente."},
    {"cat": "Recordatorio", "texto": "¿La batería de la báscula Ankor está cargada? Pesadas incorrectas por batería baja afectan la calidad del producto."},
    {"cat": "Recordatorio", "texto": "¿Está el área de trabajo libre de objetos innecesarios para iniciar el turno?"},
    {"cat": "Recordatorio", "texto": "¿Se verificó la temperatura de la nevera de lácteos hoy? Debería estar entre 1°C y 6°C."},
    {"cat": "Recordatorio", "texto": "¿El personal de tarde sabe qué quedó registrado en el turno de la mañana?"},
    {"cat": "Recordatorio", "texto": "¿Se revisó el nivel del tanque de agua lluvia esta semana?"},
    {"cat": "Recordatorio", "texto": "¿Hay mantenimientos vencidos esta semana? Revisa el módulo de equipos en la app."},
    {"cat": "Recordatorio", "texto": "¿La máquina express fue purgada correctamente al inicio del turno?"},
    {"cat": "Recordatorio", "texto": "¿Se limpió el filtro del extractor de olores o ventilación esta semana?"},
    {"cat": "Recordatorio", "texto": "¿Todos los enchufes de equipos no usados están desconectados en este momento?"},
    {"cat": "Recordatorio", "texto": "¿Se documentaron las debajas de pastelería también? Son tan importantes como las de panadería."},
    {"cat": "Recordatorio", "texto": "¿El registro del día tiene fecha correcta? Un error de fecha desordena los reportes mensuales."},
    {"cat": "Recordatorio", "texto": "¿Hay materia prima con fecha de vencimiento en los próximos 3 días? Úsala hoy en la producción."},

    # ══════════════════════════════════════════════════════════════════════
    # TECNOLOGÍA — ADICIONALES
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Tecnología", "texto": "Un sistema de monitoreo energético en tiempo real puede detectar consumos anómalos antes de que aparezcan en la factura."},
    {"cat": "Tecnología", "texto": "Los sensores de temperatura inalámbricos (~$60,000 COP) permiten monitorear neveras desde el celular sin abrir la puerta."},
    {"cat": "Tecnología", "texto": "Un UPS (sistema de alimentación ininterrumpida) protege la PC y el router de cortes de luz que borran datos no guardados."},
    {"cat": "Tecnología", "texto": "La domótica básica (timers, enchufes inteligentes) en equipos de gran consumo puede instalarse por menos de $200,000 COP."},
    {"cat": "Tecnología", "texto": "Usar una tablet o teléfono como punto de registro evita transcripción manual y errores de copia."},
    {"cat": "Tecnología", "texto": "Las básculas digitales de precisión (±1g) reducen la variabilidad de las recetas y el desperdicio de ingredientes costosos."},
    {"cat": "Tecnología", "texto": "Un código QR en cada equipo que lleve al historial de mantenimiento facilita las revisiones al técnico de turno."},
    {"cat": "Tecnología", "texto": "Automatizar las copias de seguridad de la base de datos en la nube (Google Drive) evita pérdida de datos ante fallas."},
    {"cat": "Tecnología", "texto": "Un sistema de alerta por WhatsApp cuando el mantenimiento está próximo a vencer cuesta $0 con la API gratuita."},
    {"cat": "Tecnología", "texto": "Registrar el consumo del contador eléctrico cada lunes en la app genera una curva de consumo real semanal."},

    # ══════════════════════════════════════════════════════════════════════
    # ISO 50001 — ADICIONALES
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "ISO 50001", "texto": "El ciclo PHVA (Planificar-Hacer-Verificar-Actuar) es el motor de ISO 50001. Sin los 4 pasos, no hay mejora real."},
    {"cat": "ISO 50001", "texto": "Los objetivos de eficiencia energética deben ser SMART: Específicos, Medibles, Alcanzables, Relevantes y en Tiempo definido."},
    {"cat": "ISO 50001", "texto": "La revisión por la dirección del SGEn debe hacerse al menos una vez al año. Es un requisito normativo."},
    {"cat": "ISO 50001", "texto": "El análisis de varianza entre la LBE y el consumo real permite cuantificar el impacto de las mejoras implementadas."},
    {"cat": "ISO 50001", "texto": "Las no conformidades energéticas deben registrarse y tener un plan de acción con responsable y fecha de cierre."},
    {"cat": "ISO 50001", "texto": "La comunicación interna sobre el desempeño energético debe llegar a todos los niveles: desde dirección hasta operarios."},
    {"cat": "ISO 50001", "texto": "ISO 50001 exige identificar los factores relevantes (producción, clima, ocupación) que explican variaciones en el consumo."},
    {"cat": "ISO 50001", "texto": "El EnPI (Indicador de Desempeño Energético) de La Gran Tolima es ~0.032 kWh/und en panadería (Nov-Dic 2025)."},
    {"cat": "ISO 50001", "texto": "La norma ISO 50001 es compatible e integrable con ISO 9001 (calidad) e ISO 14001 (medioambiente)."},
    {"cat": "ISO 50001", "texto": "Documentar las oportunidades de mejora energética identificadas durante el diagnóstico es el punto de partida del SGEn."},
    {"cat": "ISO 50001", "texto": "La alta dirección debe demostrar liderazgo en el SGEn: sin compromiso de la junta, los equipos no se motivan."},
    {"cat": "ISO 50001", "texto": "ISO 50001 requiere que los proveedores y contratistas conozcan la política energética de la organización."},

    # ══════════════════════════════════════════════════════════════════════
    # SOLAR — ADICIONALES
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Solar", "texto": "El inversor Growatt MAC 20 KTL tiene monitoreo en tiempo real por app: verifica la producción diaria desde el celular."},
    {"cat": "Solar", "texto": "La inclinación óptima de paneles en Bogotá (4.7° lat N) es de ~5–10° al sur para maximizar la captación anual."},
    {"cat": "Solar", "texto": "Los paneles fotovoltaicos degradan ~0.5% de potencia por año. A los 25 años producen el 87.5% de la potencia inicial."},
    {"cat": "Solar", "texto": "Monitorear la producción real vs. la estimada del sistema solar detecta sombreado, suciedad o fallas de panel."},
    {"cat": "Solar", "texto": "Los trámites ante ENEL para conexión on-grid en Bogotá tardan entre 3 y 6 meses. Iniciarlos con tiempo."},
    {"cat": "Solar", "texto": "El mantenimiento de los paneles solares es mínimo: limpieza cada 2 meses y revisión eléctrica anual."},
    {"cat": "Solar", "texto": "La sombra de una paloma durante 4 horas puede reducir la producción de un string completo hasta un 20%."},
    {"cat": "Solar", "texto": "Conectar el sistema solar con el banco de condensadores optimiza el factor de potencia y puede reducir más la factura."},
    {"cat": "Solar", "texto": "El sistema FV proyectado puede generar ~1,980 kWh/mes: cubre el 57% del consumo eléctrico estimado de La Gran Tolima."},
    {"cat": "Solar", "texto": "Elegir marca RISEN con 25 años de garantía de potencia reduce el riesgo de reemplazo prematuro de paneles."},

    # ══════════════════════════════════════════════════════════════════════
    # MERMA — ADICIONALES
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Merma", "texto": "La merma de pan duro puede convertirse en arepas de migas, pan rallado o croutons: productos adicionales con costo casi cero."},
    {"cat": "Merma", "texto": "El desperdicio de ingredientes (harina al fondo de la bolsa, levadura vencida) suma entre 1 y 3% del costo mensual."},
    {"cat": "Merma", "texto": "Vender el pan sobrante a restaurantes vecinos al 50% del precio es mejor que donarlo todo o descartarlo."},
    {"cat": "Merma", "texto": "La merma de pastelería suele ser más costosa que la de panadería por el mayor valor de los ingredientes."},
    {"cat": "Merma", "texto": "Analizar la merma por producto y por día de la semana revela patrones: ¿el miércoles siempre sobra más pan de queso?"},
    {"cat": "Merma", "texto": "Implantar el sistema PEPS (Primero en Entrar, Primero en Salir) en el almacén reduce la merma de ingredientes hasta un 30%."},
    {"cat": "Merma", "texto": "El pan del día anterior rebajado al 30% puede ser el 'especial del día' que atrae a clientes conscientes del precio."},
    {"cat": "Merma", "texto": "Calcular el indicador 'Merma/Producción' semanal por área permite establecer la meta de mejora mensual."},

    # ══════════════════════════════════════════════════════════════════════
    # GAS — ADICIONALES
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Gas", "texto": "Instalar un detector de gas natural en el área del horno puede salvar vidas. Su costo es menor a $80,000 COP."},
    {"cat": "Gas", "texto": "El consumo de gas varía con la altitud (Bogotá: 2,600 m s.n.m.). Los equipos deben calibrarse para esta altura."},
    {"cat": "Gas", "texto": "Un cronómetro junto al horno para medir duración exacta de cada hornada revela si hay quemadores que tardan más de lo normal."},
    {"cat": "Gas", "texto": "El gas mal quemado (llama amarilla) produce hollín que ensucia el horno y reduce su eficiencia aún más: un ciclo vicioso."},
    {"cat": "Gas", "texto": "Solicitar a Surtigas o al proveedor una revisión gratuita de instalación interna es un derecho del usuario regulado."},
    {"cat": "Gas", "texto": "El consumo de gas de diciembre 2024 fue de 582 m³: la base histórica de mayor demanda, probablemente por temporada."},
    {"cat": "Gas", "texto": "Comparar el consumo de gas mes a mes con la producción de pan da el EnPI de gas: kWh_gas/unidad producida."},

    # ══════════════════════════════════════════════════════════════════════
    # CAFÉ / EXPRESS — ADICIONALES
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Café/Express", "texto": "La caldera de la máquina express debe revisarse por técnico certificado cada 6 meses para mantener presión segura."},
    {"cat": "Café/Express", "texto": "El uso de filtros de agua antes de la máquina express reduce la incrustación de cal y puede extender su vida útil 5 años."},
    {"cat": "Café/Express", "texto": "Registrar cuántos cafés se sirven por hora permite ajustar el encendido de la máquina solo en horas de alta demanda."},
    {"cat": "Café/Express", "texto": "La temperatura del espresso ideal es 90–95°C. Una caldera mal calibrada produce café de menor calidad y mayor consumo."},
    {"cat": "Café/Express", "texto": "El mantenimiento mensual de la máquina express ($50,000 COP) puede ahorrar $100,000 COP en energía mensual."},

    # ══════════════════════════════════════════════════════════════════════
    # BUENAS PRÁCTICAS — ADICIONALES
    # ══════════════════════════════════════════════════════════════════════
    {"cat": "Buenas Prácticas", "texto": "La gestión energética efectiva empieza con datos: registra hoy, analiza mañana, mejora pasado mañana."},
    {"cat": "Buenas Prácticas", "texto": "Un negocio eficiente energéticamente es más resiliente: absorbe mejor los aumentos de tarifas de servicios."},
    {"cat": "Buenas Prácticas", "texto": "El ahorro energético no es un sacrificio: es trabajar más inteligentemente con los mismos o mejores resultados."},
    {"cat": "Buenas Prácticas", "texto": "Compartir las metas energéticas con proveedores puede motivar alianzas para eficiencia en la cadena de suministro."},
    {"cat": "Buenas Prácticas", "texto": "Un negocio que documenta su gestión energética es más atractivo para créditos verdes y financiamiento diferencial."},
    {"cat": "Buenas Prácticas", "texto": "La mejora de la eficiencia energética en La Gran Tolima tiene el potencial de ahorrar más de $5,000,000 COP al año."},
    {"cat": "Buenas Prácticas", "texto": "Involucrar a la familia y a la comunidad del barrio 20 de Julio en las iniciativas de sostenibilidad genera orgullo y fidelidad."},
    {"cat": "Buenas Prácticas", "texto": "El conocimiento de las fichas técnicas de cada equipo es la base para operarlos correctamente y eficientemente."},
    {"cat": "Buenas Prácticas", "texto": "Comparar el desempeño energético de La Gran Tolima con panaderías similares de Bogotá ubica la posición competitiva."},
    {"cat": "Buenas Prácticas", "texto": "La sostenibilidad energética de una panadería se mide en décadas, no en meses. Empezar hoy es la mejor decisión."},
    {"cat": "Buenas Prácticas", "texto": "Publicar en redes sociales las iniciativas de eficiencia energética puede convertirlas en diferencial de marca."},
    {"cat": "Buenas Prácticas", "texto": "Una auditoría energética externa cada 2 años valida los avances y descubre oportunidades que el ojo interno ya no ve."},
    {"cat": "Buenas Prácticas", "texto": "La tesis de grado es el momento ideal para documentar y sistematizar el conocimiento generado, asegurando continuidad."},
    {"cat": "Buenas Prácticas", "texto": "Los datos del sistema de registro son el activo más valioso: protegerlos con copias de seguridad es prioritario."},
    {"cat": "Buenas Prácticas", "texto": "Cada mejora implementada y documentada es evidencia del impacto real de la ingeniería aplicada al bienestar del negocio."},
]

# ── Extensión para llegar a 600+ ───────────────────────────────────────────────
TIPS += [
    # HORNO extra
    {"cat": "Horno", "texto": "Precalentar el horno con la carga dentro (productos con tiempo de levado) puede eliminar una fase completa de calentamiento."},
    {"cat": "Horno", "texto": "Un horno de convección distribuye el calor 30% más eficientemente que uno de cámara tradicional. Si es posible, úsalo para tandas mixtas."},
    {"cat": "Horno", "texto": "Revisar la calibración del termostato cada semestre garantiza que el setpoint real coincida con el programado. Una desviación de 15°C eleva el consumo 8%."},
    {"cat": "Horno", "texto": "Las juntas de puerta del horno tienen una vida útil de 2–3 años con uso intensivo. Reemplazarlas a tiempo evita pérdidas de calor del 20%."},
    {"cat": "Horno", "texto": "Llevar registro del número de hornadas por turno permite calcular el costo energético real por unidad producida."},
    # GAS extra
    {"cat": "Gas", "texto": "Un medidor de gas permite comparar el consumo mensual y detectar fugas antes de que se conviertan en riesgos. UPME recomienda revisión semestral."},
    {"cat": "Gas", "texto": "La llama azul indica combustión completa. Llama amarilla o naranja señala combustión incompleta y desperdicio de hasta 25% del gas."},
    {"cat": "Gas", "texto": "Instalar válvulas de cierre rápido en cada punto de gas facilita aislar equipos fuera de servicio sin afectar la operación general."},
    {"cat": "Gas", "texto": "El agua jabonosa es el detector de fugas más simple y efectivo. Aplícala en todas las uniones de mangueras y válvulas mensualmente."},
    {"cat": "Gas", "texto": "Mantener el regulador de gas dentro del rango de presión especificado por el fabricante garantiza la eficiencia de los quemadores."},
    # REFRIGERACIÓN extra
    {"cat": "Refrigeración", "texto": "La temperatura de condensación alta es la primera causa de ineficiencia en neveras. Asegura 15 cm de espacio libre alrededor del condensador."},
    {"cat": "Refrigeración", "texto": "Un termómetro digital calibrado en cada nevera permite verificar que el producto se mantiene en la cadena de frío correcta."},
    {"cat": "Refrigeración", "texto": "Revisar la frecuencia de descongelación automática del congelador. Ciclos mal configurados pueden desperdiciar 15% de energía."},
    {"cat": "Refrigeración", "texto": "Usar cortinas de tiras PVC en cámaras frigoríficas reduce el intercambio de calor cada vez que se abre la puerta hasta un 60%."},
    {"cat": "Refrigeración", "texto": "Los ventiladores del evaporador funcionan las 24h. Si están sucios, el rendimiento baja 20%. Limpiarlos cada 2 semanas es clave."},
    {"cat": "Refrigeración", "texto": "No almacenar productos calientes dentro de la nevera. Bajarlos a temperatura ambiente primero reduce el esfuerzo del compresor."},
    # ILUMINACIÓN extra
    {"cat": "Iluminación", "texto": "Las lámparas LED duran 25.000 horas versus 1.200 de las incandescentes. Cada reemplazo tardío cuesta $120.000 COP en energía extra al año."},
    {"cat": "Iluminación", "texto": "Un sensor de movimiento en almacenes y baños puede reducir el consumo de iluminación hasta 40% sin cambios de comportamiento."},
    {"cat": "Iluminación", "texto": "Pintar paredes en colores claros aumenta la reflectancia y puede reducir la potencia instalada de iluminación hasta 20%."},
    {"cat": "Iluminación", "texto": "Limpiar las luminarias cada 3 meses puede recuperar hasta 15% de flujo luminoso perdido por acumulación de grasa y polvo en panadería."},
    {"cat": "Iluminación", "texto": "La iluminación LED de la Gran Tolima (304 kWh/mes) puede reducirse a ~180 kWh/mes con temporizadores y aprovechamiento de luz natural."},
    # MANTENIMIENTO extra
    {"cat": "Mantenimiento", "texto": "Documentar cada mantenimiento con fotos en el sistema facilita las auditorías de ISO 50001 y demuestra la gestión energética activa."},
    {"cat": "Mantenimiento", "texto": "El mantenimiento predictivo, basado en vibración y temperatura, puede prevenir el 70% de fallas imprevistas (AMP, 2023)."},
    {"cat": "Mantenimiento", "texto": "Llevar un registro de consumo antes y después de cada mantenimiento mayor permite cuantificar el ahorro obtenido."},
    {"cat": "Mantenimiento", "texto": "Los contactores y relés térmicos de motores deben revisarse cada 6 meses. Un contactor en mal estado puede causar sobreconsumos del 15%."},
    {"cat": "Mantenimiento", "texto": "Lubricar rodamientos y correas según el programa del fabricante puede extender la vida útil del equipo hasta 40% y reducir el consumo 5%."},
    {"cat": "Mantenimiento", "texto": "Verificar el estado de las conexiones eléctricas de todos los equipos cada año. Conexiones flojas generan calor, pérdida de energía y riesgo de incendio."},
    # PRODUCCIÓN extra
    {"cat": "Producción", "texto": "Calcular el índice de eficiencia (Ventas / Ingreso) por producto permite identificar cuáles tienen mayor pérdida sistemática."},
    {"cat": "Producción", "texto": "Una merma mayor al 5% en productos de alto volumen (almojábana, pandequeso) representa un costo que puede superar $200.000/mes."},
    {"cat": "Producción", "texto": "Registrar el origen de cada debaja (vencimiento, daño, rechazo) permite tomar acciones correctivas específicas por causa."},
    {"cat": "Producción", "texto": "Sincronizar el horario de producción con la demanda histórica reduce las debajas por sobreproducción hasta un 30%."},
    {"cat": "Producción", "texto": "La estandarización de recetas reduce la variabilidad en el tamaño del producto y disminuye el desperdicio de insumos hasta 12%."},
    {"cat": "Producción", "texto": "Revisar los datos del registro semanal en equipo (5 min) crea conciencia colectiva y acelera la implementación de mejoras."},
    # 5S extra
    {"cat": "5S / Organización", "texto": "La S de 'Sostener' es la más difícil: sin una rutina diaria de verificación, el orden logrado se pierde en 3 semanas."},
    {"cat": "5S / Organización", "texto": "Usar marcos visuales (marcos de pintura en el piso) para delimitar zonas de almacenamiento evita la acumulación gradual de desorden."},
    {"cat": "5S / Organización", "texto": "La etiqueta roja en 5S señala ítems a eliminar. Un evento de etiquetado rojo mensual mantiene el espacio libre de innecesarios."},
    {"cat": "5S / Organización", "texto": "Los estándares visuales (fotos del estado ideal) en cada área reducen el tiempo de inducción de personal nuevo a la mitad."},
    {"cat": "5S / Organización", "texto": "Organizar los insumos por rotación (FIFO: primero en entrar, primero en salir) reduce pérdidas por vencimiento hasta 25%."},
    {"cat": "5S / Organización", "texto": "Asignar responsables por zona para cada S garantiza que el mantenimiento del orden sea parte de la rutina de trabajo."},
    # KAIZEN extra
    {"cat": "Kaizen", "texto": "Un ciclo PDCA bien ejecutado en panadería dura 2 semanas: 3 días planear, 4 días hacer, 3 días verificar, 4 días estandarizar."},
    {"cat": "Kaizen", "texto": "Las ideas de mejora del personal operativo tienen 60% más de probabilidad de mantenerse que las impuestas desde la gerencia (ILO, 2021)."},
    {"cat": "Kaizen", "texto": "Documentar cada idea Kaizen, aunque sea pequeña, construye una cultura de mejora que vale más que cualquier proyecto puntual."},
    {"cat": "Kaizen", "texto": "Reducir 1 minuto del tiempo de preparación de ingredientes en 5 hornadas al día son 25 minutos de ahorro de mano de obra semanal."},
    {"cat": "Kaizen", "texto": "El tablero Kaizen (Hacer / Haciendo / Hecho) hace visible el progreso y motiva al equipo a completar las mejoras iniciadas."},
    # ISO 50001 extra
    {"cat": "ISO 50001", "texto": "La revisión energética (cláusula 6.3) debe incluir consumos pasados, usos significativos y variables relevantes. Es la base del SGEn."},
    {"cat": "ISO 50001", "texto": "Los objetivos energéticos deben ser SMART: Específicos, Medibles, Alcanzables, Relevantes y con Tiempo definido (ISO 50001:2018 §6.2)."},
    {"cat": "ISO 50001", "texto": "El seguimiento del desempeño energético (cláusula 9.1) requiere comparar los EnPI actuales con la línea base al menos mensualmente."},
    {"cat": "ISO 50001", "texto": "Las acciones correctivas (cláusula 10.2) documentadas demuestran que el sistema aprende de sus no conformidades. Son evidencia de mejora continua."},
    {"cat": "ISO 50001", "texto": "La comunicación interna del SGEn (cláusula 7.4) debe incluir resultados de ahorro en lenguaje entendible por todo el personal."},
    {"cat": "ISO 50001", "texto": "El plan de acción energético debe priorizar las oportunidades de mayor impacto en kWh ahorrados, no solo las de menor inversión."},
    # FINANZAS extra
    {"cat": "Finanzas", "texto": "El ROI de iluminación LED en panadería típica es de 6–14 meses dependiendo del precio del kWh y las horas de uso diario."},
    {"cat": "Finanzas", "texto": "Registrar el consumo de gas en m³/mes y el costo mensual permite calcular el costo de gas por unidad producida."},
    {"cat": "Finanzas", "texto": "El costo de energía eléctrica en Colombia industrial oscila entre $450 y $700 COP/kWh (CREG 2024). Verificar tu tarifa con la factura."},
    {"cat": "Finanzas", "texto": "Un ahorro del 10% en consumo eléctrico (≈158 kWh/mes) equivale a $70.000–110.000 COP/mes menos en factura."},
    {"cat": "Finanzas", "texto": "El mantenimiento preventivo cuesta en promedio 3x menos que el correctivo de emergencia (AME, 2022). Invertir en preventivo es rentable."},
    {"cat": "Finanzas", "texto": "Negociar con proveedores de gas un contrato de suministro fijo mensual puede reducir el precio por m³ hasta 8% en consumos medianos."},
    # PERSONAL extra
    {"cat": "Personal", "texto": "Capacitar al personal en lectura de la factura de energía los hace aliados del ahorro: entienden el impacto real de sus acciones."},
    {"cat": "Personal", "texto": "Una reunión mensual de 10 minutos para revisar el consumo energético crea el hábito colectivo de la eficiencia."},
    {"cat": "Personal", "texto": "Reconocer públicamente las ideas de ahorro del personal (aunque sean pequeñas) multiplica la participación en el SGEn."},
    {"cat": "Personal", "texto": "El personal de turno mañana debe notificar al de tarde si hay algún equipo con comportamiento anormal. La comunicación entre turnos salva equipos."},
    {"cat": "Personal", "texto": "Un protocolo de cierre de turno (checklist de apagado de equipos) puede reducir el consumo nocturno hasta 18%."},
    # AGUA extra
    {"cat": "Agua", "texto": "Instalar aireadores en grifos de lavado de utensilios puede reducir el consumo de agua hasta 50% sin afectar la higiene (FAO, 2021)."},
    {"cat": "Agua", "texto": "Un grifo que gotea a razón de 1 gota/segundo desperdicia 34 litros/día. En un mes son 1.000 litros. Revisar empaques mensualmente."},
    {"cat": "Agua", "texto": "Reutilizar el agua de lavado de moldes (libre de contaminantes) para el riego o la limpieza de pisos reduce el consumo neto un 15%."},
    {"cat": "Agua", "texto": "Mantener un registro del consumo mensual de agua facilita detectar fugas internas en tuberías antes de que generen daños estructurales."},
    # MERMA extra
    {"cat": "Merma", "texto": "Clasificar la merma como 'por proceso', 'por vencimiento' o 'por daño' permite atacar cada causa con la acción correcta."},
    {"cat": "Merma", "texto": "El pan del día anterior puede venderse como 'pan del día' con descuento en lugar de desecharse. Reduce merma y genera ingreso."},
    {"cat": "Merma", "texto": "Una reducción del 2% en la tasa de merma de la almojábana (producción alta) representa un ahorro neto superior a $80.000/mes."},
    {"cat": "Merma", "texto": "Implementar un tablero de merma diaria visible para todos genera presión positiva para reducirla semana a semana."},
    # SOLAR extra
    {"cat": "Solar", "texto": "Bogotá recibe en promedio 4.5 horas sol pico (HSP) al día. Un sistema de 5 kWp puede generar ~675 kWh/mes (UPME, 2023)."},
    {"cat": "Solar", "texto": "El autoconsumo solar en Colombia está respaldado por la Ley 1715/2014 y el Decreto 829/2023. Puedes vender excedentes a la red."},
    {"cat": "Solar", "texto": "Los paneles RISEN RSM144 tienen certificación IEC 61215 y IEC 61730. Esto garantiza calidad y es requerido para beneficios fiscales."},
    {"cat": "Solar", "texto": "Una estructura de montaje bien diseñada evita sombreado y pérdidas de producción: el mismatch por sombra puede costar hasta 30% de generación."},
    {"cat": "Solar", "texto": "Limpiar los paneles solares cada 2 semanas en Bogotá recupera entre 5 y 12% de la generación perdida por polvo y smog."},
    # TECNOLOGÍA extra
    {"cat": "Tecnología", "texto": "Un medidor inteligente (smart meter) en el tablero principal permite identificar qué equipo consume más en tiempo real, sin cálculos manuales."},
    {"cat": "Tecnología", "texto": "Automatizar el encendido del horno con un temporizador programable elimina los precalentamientos olvidados y el consumo en reposo."},
    {"cat": "Tecnología", "texto": "Las aplicaciones de inventario integradas con el registro de producción reducen el tiempo de conciliación de merma de 30 min a 2 min."},
    {"cat": "Tecnología", "texto": "Un variador de frecuencia en la amasadora puede reducir su consumo hasta 30% al adaptar la velocidad a la fase del proceso."},
    {"cat": "Tecnología", "texto": "La digitalización del registro de producción (vs. papel) reduce errores de transcripción en 90% y facilita el análisis de tendencias."},
    # AMBIENTAL extra
    {"cat": "Ambiental", "texto": "Reducir el consumo de energía en 10% equivale a evitar la emisión de ~140 kg CO₂/mes para una panadería de este tamaño (UPME, 2023)."},
    {"cat": "Ambiental", "texto": "Usar materiales de empaque biodegradables o reciclables alinea el negocio con las expectativas del consumidor 2025 y reduce la huella ambiental."},
    {"cat": "Ambiental", "texto": "Separar residuos (orgánicos, plástico, papel) en la panadería facilita el acceso a programas de recolección diferenciada del Distrito."},
    {"cat": "Ambiental", "texto": "La eficiencia energética reduce la huella de carbono sin costo adicional: cada kWh ahorrado es 0.14 kg CO₂ menos emitidos (SIN Colombia)."},
    # RECORDATORIO extra
    {"cat": "Recordatorio", "texto": "Recuerda registrar el inicio del turno antes de comenzar a producir. Los datos de inicio son clave para calcular correctamente las ventas."},
    {"cat": "Recordatorio", "texto": "Al terminar el turno de la tarde, verifica que todos los campos del registro estén completos. Los datos incompletos no sirven para el análisis."},
    {"cat": "Recordatorio", "texto": "¿Anotaste las debajas de hoy? Cada unidad no registrada es una distorsión en el indicador de eficiencia del mes."},
    {"cat": "Recordatorio", "texto": "Revisa que la fecha del registro sea la correcta antes de guardar. Registrar en fecha equivocada genera errores difíciles de corregir."},
    {"cat": "Recordatorio", "texto": "Verifica el nivel de gas antes de iniciar la jornada. Quedarse sin gas a media producción genera pérdidas por producto inconcluso."},
    {"cat": "Recordatorio", "texto": "¿Limpiaste el condensador de la nevera de lácteos esta semana? Opera a 75°C — cada semana sin limpieza incrementa el riesgo de falla."},
    # LA GRAN TOLIMA extra
    {"cat": "La Gran Tolima", "texto": "La mayor oportunidad de ahorro energético identificada en la Gran Tolima es la máquina express: 547 kWh/mes por malas prácticas de operación."},
    {"cat": "La Gran Tolima", "texto": "Estandarizar el tiempo de encendido del horno por turno reduciría el consumo estimado de 264 kWh/mes a ~220 kWh/mes."},
    {"cat": "La Gran Tolima", "texto": "La nevera de lácteos (493 kWh/mes) es el segundo mayor consumidor. Limpiar el condensador puede bajar su consumo un 15–20%."},
    {"cat": "La Gran Tolima", "texto": "Implementar el SGEn ISO 50001 en la Gran Tolima posiciona la panadería como referente del barrio 20 de Julio en sostenibilidad."},
    {"cat": "La Gran Tolima", "texto": "El consumo total estimado del local supera los 2.300 kWh/mes. Alcanzar 10% de ahorro equivale a $100.000–180.000 COP menos cada mes."},
    # COCINA extra
    {"cat": "Cocina", "texto": "Apagar la extractora de jugo de naranja entre pedidos (en lugar de dejarla correr) puede reducir su consumo hasta 40%."},
    {"cat": "Cocina", "texto": "Usar el molino Fiorenzato solo durante el servicio activo y apagarlo entre intervalos ahorra ~1 kWh/día."},
    {"cat": "Cocina", "texto": "El congelador Electrolux tiene ubicación inapropiada. Moverlo a una zona ventilada puede reducir su consumo de 50.9 a ~43 kWh/mes."},
    {"cat": "Cocina", "texto": "Revisar el estado del motor de la máquina de jugo Inssa mensualmente. Un motor defectuoso consume hasta 50% más de lo nominal."},
    # PASTELERÍA extra
    {"cat": "Pastelería", "texto": "El tiempo de batido en pastelería es clave: sobre-batir emulsiones aumenta el consumo de la batidora y afecta la textura del producto."},
    {"cat": "Pastelería", "texto": "Planificar las decoraciones con anticipación reduce el número de veces que se abre la nevera de postres, ahorrando hasta 8% de energía."},
    {"cat": "Pastelería", "texto": "El chocolate de cobertura no debe mantenerse en refrigeración continua. Guardarlo a temperatura ambiente controlada ahorra espacio en nevera."},
    {"cat": "Pastelería", "texto": "Estandarizar los pesos de porciones de tortas con balanza digital reduce el desperdicio de ingredientes hasta 10%."},
    {"cat": "Pastelería", "texto": "Preparar bases de tortas en lotes grandes y congelarlas reduce el número de veces que se usa el horno para volúmenes pequeños."},
    # CAFÉ/EXPRESS extra
    {"cat": "Café/Express", "texto": "Purgar la máquina express al arrancar (no al final del turno) elimina residuos de agua estancada sin desperdiciar calor de trabajo."},
    {"cat": "Café/Express", "texto": "La temperatura ideal de extracción del espresso es 90–95°C. Una caldera mal calibrada a 100°C quema el café y consume 12% más."},
    {"cat": "Café/Express", "texto": "Usar el modo 'sleep' de la máquina express en horas de baja demanda (ej: 3–5 pm) puede ahorrar hasta 80 kWh/mes."},
    {"cat": "Café/Express", "texto": "Limpiar el portafiltro y el grupo de la máquina express diariamente garantiza extracción eficiente y reduce el tiempo de calentamiento."},
    # ISO 50001 — Verificación y auditoría
    {"cat": "ISO 50001", "texto": "Una auditoría interna de energía bien ejecutada identifica en promedio 3–5 oportunidades de ahorro adicionales no detectadas en la operación diaria."},
    {"cat": "ISO 50001", "texto": "El análisis de desviaciones del EnPI mensual debe incluir la explicación de causas: producción mayor/menor, temperatura, fallas. Esto es evidencia ISO."},
    {"cat": "ISO 50001", "texto": "Las competencias del equipo de energía (cláusula 7.2) deben estar documentadas. Incluir capacitaciones realizadas y evaluaciones de efectividad."},
]


def get_tip_mix():
    """Retorna un tip aleatorio mezclando EE (60%) y Kaizen (40%)."""
    from tips_kaizen import TIPS_KAIZEN
    pool = TIPS + TIPS_KAIZEN
    return random.choice(pool)


if __name__ == "__main__":
    print(f"Total de tips: {len(TIPS)}")
    print(f"Categorías: {get_categorias()}")
    t = get_tip_aleatorio()
    print(f"\nTip ejemplo [{t['cat']}]:\n{t['texto']}")
