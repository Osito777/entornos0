# -*- coding: utf-8 -*-
"""
Banco de preguntas de Entornos de Desarrollo (DAW1) - Elementos del desarrollo de software.
Formato: (tema, pregunta, respuesta_correcta, [incorrecta_1, incorrecta_2], explicación)
Las opciones se barajan al mostrarlas, así que el orden aquí no importa.

Nota: el modelo en V sigue el esquema de la diapositiva (Preanálisis, Análisis, Diseño, Desarrollo,
Implantación, Pruebas de unidad, Pruebas de integración, Operación, Mantenimiento).
"""

PREGUNTAS = [
    # ------------------------------------------------------------------
    # CONCEPTOS BÁSICOS
    # ------------------------------------------------------------------
    ("Conceptos básicos",
     "El sistema operativo y los drivers son software de...",
     "Sistema",
     ["Aplicación", "Desarrollo"],
     "Software de sistema: sistema operativo y drivers."),

    ("Conceptos básicos",
     "Un navegador, una suite ofimática o un programa de edición de imagen son software de...",
     "Aplicación",
     ["Sistema", "Desarrollo"],
     "Software de aplicación: suite ofimática, navegador, edición de imagen..."),

    ("Conceptos básicos",
     "Los editores, compiladores e intérpretes son software de...",
     "Desarrollo",
     ["Sistema", "Aplicación"],
     "Software de desarrollo: sirve para crear otros programas."),

    ("Conceptos básicos",
     "En la relación hardware-software, el disco duro...",
     "Almacena de forma permanente los archivos ejecutables y los archivos de datos",
     ["Almacena de forma temporal el código binario de los ejecutables",
      "Lee y ejecuta las instrucciones de los programas"],
     "La RAM es la que almacena temporalmente; la CPU es la que ejecuta."),

    ("Conceptos básicos",
     "La memoria RAM...",
     "Almacena de forma temporal el código binario de los ejecutables y los datos necesarios",
     ["Almacena de forma permanente los archivos de datos", "Lee y ejecuta las instrucciones almacenadas"],
     "Es la memoria de trabajo del equipo mientras se ejecuta un programa."),

    ("Conceptos básicos",
     "La CPU...",
     "Lee y ejecuta las instrucciones almacenadas en la memoria RAM, así como los datos necesarios",
     ["Almacena de forma permanente los programas", "Solo se encarga de mostrar resultados por pantalla"],
     "Toma las instrucciones de la RAM."),

    ("Conceptos básicos",
     "Los dispositivos de entrada/salida (E/S) sirven para...",
     "Recoger nuevos datos desde la entrada, mostrar los resultados y leer o guardar a disco",
     ["Ejecutar las instrucciones del programa", "Almacenar el código binario de forma temporal"],
     "Son la comunicación entre el usuario, el disco y el programa."),

    ("Conceptos básicos",
     "El código fuente es...",
     "Un archivo de texto legible escrito en un lenguaje de programación",
     ["Un archivo binario no ejecutable", "Un archivo binario ejecutable"],
     "Lo escribe el programador."),

    ("Conceptos básicos",
     "El código objeto (intermedio) es...",
     "Un archivo binario no ejecutable",
     ["Un archivo de texto legible", "Un archivo binario ejecutable"],
     "Se genera si no hay errores en la compilación."),

    ("Conceptos básicos",
     "El código ejecutable es...",
     "Un archivo binario ejecutable",
     ["Un archivo de texto legible", "Un archivo binario no ejecutable"],
     "Es el que el equipo puede ejecutar directamente."),

    # ------------------------------------------------------------------
    # CICLO DE VIDA: FASES
    # ------------------------------------------------------------------
    ("Ciclo de vida: fases",
     "La ingeniería de software es la disciplina que estudia...",
     "Los principios y metodologías para el desarrollo y mantenimiento de sistemas software",
     ["El diseño de los componentes hardware de un ordenador", "Solo la escritura del código fuente"],
     "Algunos autores prefieren decir 'desarrollo de software'."),

    ("Ciclo de vida: fases",
     "Algunos autores prefieren 'desarrollo de software' a 'ingeniería de software' porque esta última...",
     "Implica niveles de rigor y prueba de procesos que no son apropiados para todo tipo de desarrollo",
     ["Es un término mucho más antiguo", "Solo se aplica a programas muy pequeños"],
     "Es una cuestión de terminología."),

    ("Ciclo de vida: fases",
     "Las fases principales del desarrollo de software son...",
     "Análisis, diseño, codificación, pruebas y mantenimiento",
     ["Planificación, ejecución, control y cierre", "Diseño, venta, instalación y baja"],
     "Es el orden del modelo en cascada."),

    ("Ciclo de vida: fases",
     "En la fase de análisis...",
     "Se determinan las necesidades del cliente y se especifican los requisitos que debe cumplir el software",
     ["Se escribe el código fuente de cada componente", "Se corrigen los defectos del sistema en explotación"],
     "El resultado es la especificación de requisitos del software."),

    ("Ciclo de vida: fases",
     "La especificación de requisitos debe evitar...",
     "Las ambigüedades y los detalles de diseño o implementación",
     ["Separar los requisitos funcionales y no funcionales", "Fijar criterios de validación"],
     "Además debe ser completa, concisa y entendible por el cliente."),

    ("Ciclo de vida: fases",
     "La especificación de requisitos debe...",
     "Separar los requisitos funcionales y no funcionales, dividir y jerarquizar el modelo y fijar criterios de validación",
     ["Incluir detalles de diseño para ayudar al programador", "Ser ambigua para dar flexibilidad al equipo"],
     "Debe evitar ambigüedades y detalles de implementación."),

    ("Ciclo de vida: fases",
     "En la fase de diseño...",
     "Se descompone y organiza el sistema en elementos componentes que pueden desarrollarse por separado",
     ["Se determinan las necesidades del cliente", "Se prueba el sistema en el entorno real"],
     "También se especifica la interrelación y funcionalidad de los componentes."),

    ("Ciclo de vida: fases",
     "Las actividades habituales de la fase de diseño son...",
     "Diseño arquitectónico, detallado, de datos y de interfaz",
     ["Diseño correctivo, perfectivo, evolutivo y adaptativo", "Diseño léxico, sintáctico y semántico"],
     "Los otros tipos son los del mantenimiento y los del análisis del compilador."),

    ("Ciclo de vida: fases",
     "En la codificación se escribe...",
     "El código fuente de cada componente",
     ["La especificación de requisitos", "La documentación de usuario"],
     "Puede usarse más de un lenguaje."),

    ("Ciclo de vida: fases",
     "El principal objetivo de las pruebas es...",
     "Descubrir defectos sometiendo al programa al máximo número de situaciones diferentes",
     ["Demostrar que el programa no tiene ningún error", "Presentar el programa al cliente"],
     "Se busca que el programa falle para encontrar los defectos."),

    ("Ciclo de vida: fases",
     "El mantenimiento correctivo consiste en...",
     "Corregir defectos",
     ["Mejorar la funcionalidad", "Adaptar el software a nuevos entornos"],
     "Es uno de los 4 tipos de mantenimiento."),

    ("Ciclo de vida: fases",
     "El mantenimiento perfectivo consiste en...",
     "Mejorar la funcionalidad",
     ["Corregir defectos", "Añadir funcionalidades nuevas"],
     "No confundir con el evolutivo."),

    ("Ciclo de vida: fases",
     "El mantenimiento evolutivo consiste en...",
     "Añadir funcionalidades nuevas",
     ["Corregir defectos", "Adaptar el software a nuevos entornos"],
     "Añade cosas que antes no existían."),

    ("Ciclo de vida: fases",
     "El mantenimiento adaptativo consiste en...",
     "Adaptar el software a nuevos entornos",
     ["Mejorar la funcionalidad existente", "Corregir defectos"],
     "Por ejemplo, un nuevo sistema operativo o hardware."),

    ("Ciclo de vida: fases",
     "El resultado de la fase de análisis es...",
     "La especificación de requisitos del software",
     ["El código fuente", "El documento de arquitectura del software"],
     "El documento de arquitectura es el resultado del diseño arquitectónico."),

    ("Ciclo de vida: fases",
     "El resultado de las pruebas de integración es...",
     "Un sistema utilizable",
     ["Unos módulos utilizables", "Un sistema aceptado"],
     "Las pruebas de unidades dan módulos utilizables y las del sistema, un sistema aceptado."),

    # ------------------------------------------------------------------
    # MODELOS: CASCADA Y CLASIFICACIÓN
    # ------------------------------------------------------------------
    ("Modelo en cascada",
     "El orden de las fases del modelo en cascada es...",
     "Análisis, diseño, codificación, pruebas y mantenimiento",
     ["Diseño, análisis, pruebas, codificación y mantenimiento", "Análisis, codificación, diseño, mantenimiento y pruebas"],
     "Las fases deben realizarse en el orden indicado."),

    ("Modelo en cascada",
     "El modelo en cascada es...",
     "El modelo de mayor antigüedad",
     ["El modelo más reciente", "Un modelo ágil"],
     "Identifica las fases principales del desarrollo software."),

    ("Modelo en cascada",
     "En el modelo en cascada, el resultado de una fase...",
     "Es la entrada de la siguiente fase",
     ["Se descarta antes de pasar a la siguiente", "Se desarrolla en paralelo con la siguiente"],
     "Cada fase alimenta a la siguiente."),

    ("Modelo en cascada",
     "La principal limitación del modelo en cascada es que...",
     "Es bastante rígido y se adapta mal al cambio continuo de especificaciones",
     ["Es demasiado flexible y no tiene fases", "Solo sirve para proyectos pequeños"],
     "Existen variantes con más o menos actividades."),

    ("Modelo en cascada",
     "Los modelos clásicos (predictivos) son...",
     "Cascada, modelo en V y construcción de prototipos",
     ["Espiral, Scrum y XP", "Kanban, Scrum y XP"],
     "El espiral es evolutivo o iterativo; Kanban, Scrum y XP son ágiles (adaptativos)."),

    # ------------------------------------------------------------------
    # MODELO EN V
    # ------------------------------------------------------------------
    ("Modelo en V",
     "Las fases del modelo en V, en orden, son...",
     "Preanálisis, análisis, diseño, desarrollo, implantación, pruebas de unidad, pruebas de integración, operación y mantenimiento",
     ["Preanálisis, análisis, diseño, desarrollo, pruebas de unidad, implantación, pruebas de integración, operación y mantenimiento",
      "Análisis, preanálisis, diseño, desarrollo, implantación, pruebas de integración, pruebas de unidad, operación y mantenimiento"],
     "En el esquema, la implantación está en el vértice de la V."),

    ("Modelo en V",
     "En el esquema del modelo en V, la fase que está en el vértice (parte más baja) es...",
     "Implantación",
     ["Desarrollo", "Pruebas de unidad"],
     "A la izquierda se baja hasta la implantación y a la derecha se sube con las pruebas."),

    ("Modelo en V",
     "En el modelo en V, 'Validar' responde a la pregunta...",
     "¿Se está haciendo el producto?",
     ["¿Se está haciendo correctamente?", "¿Cuánto cuesta el producto?"],
     "Es la pregunta de la elipse de Validar."),

    ("Modelo en V",
     "En el modelo en V, 'Verificar' responde a la pregunta...",
     "¿Se está haciendo correctamente?",
     ["¿Se está haciendo el producto?", "¿Cuándo se entrega el producto?"],
     "Es la pregunta de la elipse de Verificar."),

    ("Modelo en V",
     "En el esquema, Validar relaciona el análisis con...",
     "La operación y el mantenimiento",
     ["Las pruebas de unidad y de integración", "El desarrollo y la implantación"],
     "Se valida que el producto cumple lo que se pidió en el análisis."),

    ("Modelo en V",
     "En el esquema, Verificar relaciona el diseño con...",
     "Las pruebas de integración y las pruebas de unidad",
     ["La operación y el mantenimiento", "El preanálisis y el análisis"],
     "Se verifica que se está haciendo correctamente lo diseñado."),

    ("Modelo en V",
     "El modelo en V es muy parecido al modelo en...",
     "Cascada",
     ["Espiral", "Prototipos"],
     "También el resultado de una fase es la entrada de la siguiente."),

    ("Modelo en V",
     "En el modelo en V, los niveles superiores indican...",
     "Mayor abstracción",
     ["Mayor nivel de detalle", "Menor duración"],
     "Es una visión jerarquizada con distintos niveles."),

    ("Modelo en V",
     "En el modelo en V, los niveles inferiores indican...",
     "Mayor nivel de detalle",
     ["Mayor abstracción", "Mayor riesgo"],
     "Por eso en la base están el desarrollo y la implantación."),

    # ------------------------------------------------------------------
    # PROTOTIPOS
    # ------------------------------------------------------------------
    ("Prototipos",
     "El modelo de construcción de prototipos es útil cuando...",
     "Los requisitos no están especificados con claridad",
     ["Los requisitos están totalmente cerrados desde el principio", "No hay cliente final"],
     "Es habitual por falta de experiencia previa o por omisión del cliente."),

    ("Prototipos",
     "Los requisitos pueden no estar claros por...",
     "No existir experiencia previa, o por omisión o falta de concreción del usuario/cliente",
     ["Exceso de documentación del cliente", "Falta de programadores en el equipo"],
     "Por eso se hace un prototipo para refinarlos."),

    ("Prototipos",
     "En el modelo de prototipos, el prototipo se crea durante la fase de...",
     "Análisis, y lo prueba el cliente para refinar los requisitos",
     ["Mantenimiento, para corregir errores", "Codificación final, una vez entregado el producto"],
     "El proceso se repite las veces necesarias."),

    ("Prototipos",
     "En el modelo de prototipos, el proceso de crear y probar el prototipo se repite...",
     "Las veces que sea necesario",
     ["Una sola vez", "Exactamente tres veces"],
     "Hasta que los requisitos están refinados."),

    ("Prototipos",
     "Un prototipo rápido es aquel que...",
     "Puede estar desarrollado con otro lenguaje o herramientas y finalmente se desecha",
     ["Se diseña con el mismo lenguaje y se usa como base del proyecto", "Se entrega al cliente como producto final"],
     "El prototipo evolutivo es el que se usa como base."),

    ("Prototipos",
     "Un prototipo evolutivo es aquel que...",
     "Se diseña con el mismo lenguaje y herramientas del proyecto y se usa como base para desarrollarlo",
     ["Se desecha tras la fase de análisis", "Se hace con otro lenguaje y herramientas"],
     "Se aprovecha para construir el sistema final."),

    ("Prototipos",
     "Las etapas del ciclo de prototipos, en orden, son...",
     "Comunicación, plan rápido, modelado/diseño rápido, construcción del prototipo, desarrollo, entrega y retroalimentación",
     ["Plan rápido, comunicación, construcción del prototipo, modelado/diseño rápido, entrega y retroalimentación",
      "Comunicación, construcción del prototipo, plan rápido, modelado/diseño rápido, entrega y retroalimentación"],
     "Es un ciclo que se repite."),

    # ------------------------------------------------------------------
    # MODELO EN ESPIRAL
    # ------------------------------------------------------------------
    ("Modelo en espiral",
     "El modelo en espiral fue desarrollado por...",
     "Boehm en 1988",
     ["Toyota en los años 50", "Boehm en 2001"],
     "Es un modelo evolutivo (iterativo)."),

    ("Modelo en espiral",
     "Según la clasificación de modelos, el modelo en espiral es...",
     "Evolutivo o incremental (iterativo)",
     ["Clásico (predictivo)", "Ágil (adaptativo)"],
     "Los clásicos son cascada, V y prototipos."),

    ("Modelo en espiral",
     "En el modelo en espiral, la actividad de ingeniería corresponde a...",
     "Las fases de los modelos clásicos: análisis, diseño, codificación...",
     ["La retroalimentación del cliente", "La definición de objetivos y restricciones"],
     "Incluye desarrollo del prototipo, pruebas, codificación y diseño e implementación."),

    ("Modelo en espiral",
     "La planificación del modelo en espiral incluye...",
     "Definición de objetivos, alternativas y restricciones",
     ["Identificación y evaluación de riesgos", "Retroalimentación y aprobación del cliente"],
     "Es uno de los cuatro cuadrantes del esquema."),

    ("Modelo en espiral",
     "El análisis de riesgos del modelo en espiral incluye...",
     "Identificación de riesgos, evaluación de riesgos y estrategias de mitigación",
     ["Definición de objetivos, alternativas y restricciones", "Desarrollo del prototipo y pruebas"],
     "Es lo que lo distingue de los modelos clásicos."),

    ("Modelo en espiral",
     "La evaluación del cliente en el modelo en espiral incluye...",
     "Retroalimentación del cliente, revisión de resultados y aprobación",
     ["Identificación de riesgos y estrategias de mitigación", "Codificación, diseño e implementación"],
     "Se repite al final de cada vuelta de la espiral."),

    ("Modelo en espiral",
     "En el modelo en espiral aplicado a la programación orientada a objetos, la actividad de ingeniería da gran importancia a...",
     "La reutilización de código",
     ["La eliminación de la documentación", "La velocidad de los despliegues"],
     "Se buscan clases en biblioteca y se añaden las nuevas clases creadas."),

    ("Modelo en espiral",
     "En el esquema del modelo en espiral, cada vuelta de la espiral...",
     "Es una iteración que va desde el inicio (azul) hasta el fin (verde) de la iteración",
     ["Es una fase del modelo en cascada", "Es un sprint de dos semanas"],
     "Parte del centro: desarrollo de conceptos."),

    # ------------------------------------------------------------------
    # METODOLOGÍAS ÁGILES Y KANBAN
    # ------------------------------------------------------------------
    ("Metodologías ágiles",
     "Las metodologías ágiles se basan en...",
     "El desarrollo iterativo e incremental con equipos auto-organizados y multidisciplinarios",
     ["Un plan cerrado definido al principio", "La documentación extensiva antes de programar"],
     "Los requisitos y soluciones evolucionan con el tiempo."),

    ("Metodologías ágiles",
     "El Manifiesto por el Desarrollo Ágil valora más...",
     "El software funcionando que la documentación extensiva",
     ["Seguir un plan que responder ante el cambio", "La negociación contractual que la colaboración con el cliente"],
     "También: individuos e interacciones sobre procesos y herramientas."),

    ("Metodologías ágiles",
     "Kanban fue desarrollado inicialmente por...",
     "Toyota, para la industria de fabricación de productos",
     ["Google, para el desarrollo de buscadores", "IBM, para los grandes ordenadores"],
     "Controla por demanda la fabricación en la cantidad y tiempo necesarios."),

    ("Metodologías ágiles",
     "Las columnas de una pizarra kanban son...",
     "To do, Doing y Done",
     ["Plan, Do, Check", "Backlog, Sprint y Review"],
     "Por hacer, en proceso y hecho."),

    ("Metodologías ágiles",
     "Kanban también se denomina...",
     "Sistema de tarjetas",
     ["Sistema de sprints", "Programación por parejas"],
     "Cada tarea es una tarjeta que se mueve por el tablero."),

    ("Metodologías ágiles",
     "El enfoque de Kanban es...",
     "Entregar el máximo valor al cliente utilizando los recursos justos (lean manufacturing)",
     ["Planificar todo el proyecto antes de empezar", "Cerrar los requisitos en el primer mes"],
     "Es un enfoque lean."),

    # ------------------------------------------------------------------
    # SCRUM
    # ------------------------------------------------------------------
    ("Scrum",
     "En Scrum, los sprints son iteraciones regulares de...",
     "2, 3 o 4 semanas",
     ["1 día", "6 meses"],
     "Al final de cada una se obtiene una entrega parcial utilizable por el cliente."),

    ("Scrum",
     "El Product Owner es...",
     "'La voz del cliente': define los criterios de aceptación y asegura que se cumplan",
     ["El que asegura que se sigue la metodología Scrum", "El equipo de desarrollo auto-organizado"],
     "El Scrum Master es quien vela por la metodología."),

    ("Scrum",
     "El Scrum Master...",
     "Asegura que se sigue la metodología Scrum, motiva y facilita el trabajo del equipo",
     ["Define los criterios de aceptación del cliente", "Programa todo el producto"],
     "No es un jefe del equipo, es un facilitador."),

    ("Scrum",
     "El equipo (Team) de Scrum es...",
     "Un equipo de desarrollo auto-organizado y multifuncional, de entre 6 y 10 miembros",
     ["Un equipo de más de 30 personas con un jefe de proyecto", "Un único programador"],
     "Según los apuntes: entre 6 y 10 miembros."),

    ("Scrum",
     "El Product Backlog es...",
     "Una lista ordenada con los requisitos del producto",
     ["La lista de requisitos del sprint actual", "El estado del producto tras cada sprint"],
     "El Sprint Backlog es la parte que se desarrolla durante el sprint."),

    ("Scrum",
     "El Sprint Backlog es...",
     "La lista de requisitos sacados del backlog para su desarrollo durante el sprint",
     ["La lista ordenada con todos los requisitos del producto", "El estado del producto tras cada sprint"],
     "El estado del producto tras cada sprint es el incremento."),

    ("Scrum",
     "El incremento es...",
     "El estado del producto después de cada sprint",
     ["La lista de requisitos del producto", "La reunión final del sprint"],
     "Es la entrega parcial utilizable por el cliente."),

    ("Scrum",
     "La reunión Daily Scrum dura como máximo...",
     "15 minutos",
     ["1 hora", "4 horas"],
     "Es una reunión diaria de puesta en común sobre la marcha del sprint."),

    ("Scrum",
     "La Sprint Planning, reunión inicial donde se planifica el trabajo del sprint, dura como máximo...",
     "8 horas",
     ["15 minutos", "3 horas"],
     "El sprint completo dura como máximo 1 mes."),

    ("Scrum",
     "La Scrum Review es la reunión final para...",
     "Evaluar el incremento obtenido (duración máxima: 4 horas)",
     ["Evaluar la correcta aplicación de la metodología Scrum", "Planificar el trabajo del sprint"],
     "La retrospectiva evalúa la aplicación de Scrum."),

    ("Scrum",
     "La Scrum Retrospective es la reunión final para...",
     "Evaluar la correcta aplicación de la metodología Scrum (duración máxima: 3 horas)",
     ["Evaluar el incremento obtenido (duración máxima: 4 horas)", "Planificar el siguiente sprint (duración máxima: 8 horas)"],
     "Es distinta de la Scrum Review."),

    # ------------------------------------------------------------------
    # XP
    # ------------------------------------------------------------------
    ("XP",
     "¿Cuál de estos es uno de los valores de XP (programación extrema)?",
     "Simplicidad (junto a comunicación, retroalimentación, valentía y respeto)",
     ["Rigidez", "Burocracia"],
     "Los 5 valores: simplicidad, comunicación, retroalimentación, valentía o coraje, respeto o humildad."),

    ("XP",
     "En XP, el cliente...",
     "Se integra en el equipo de desarrollo",
     ["Solo participa al final del proyecto", "No participa; solo recibe el producto"],
     "Es una de las características de XP."),

    ("XP",
     "La programación por parejas es una característica de...",
     "XP (programación extrema)",
     ["El modelo en cascada", "El modelo en V"],
     "Junto a integración continua, pruebas y refactorización."),

    ("XP",
     "En XP, la jornada de trabajo recomendada es de...",
     "40 horas semanales",
     ["60 horas semanales", "20 horas semanales"],
     "Es una de las características de XP."),

    ("XP",
     "En XP, la propiedad del código es...",
     "Compartida",
     ["Individual de cada programador", "Del cliente"],
     "Además se siguen estándares de codificación."),

    # ------------------------------------------------------------------
    # LENGUAJES DE PROGRAMACIÓN
    # ------------------------------------------------------------------
    ("Lenguajes de programación",
     "Para obtener código binario ejecutable hay dos opciones:",
     "Compilar o interpretar",
     ["Enlazar o depurar", "Instalar o desinstalar"],
     "Ambos procesos parten del código fuente."),

    ("Lenguajes de programación",
     "La compilación o interpretación del código fuente se lleva a cabo en dos fases:",
     "Análisis léxico y análisis sintáctico",
     ["Análisis léxico y análisis semántico", "Análisis sintáctico y análisis lógico"],
     "No se realiza análisis semántico."),

    ("Lenguajes de programación",
     "Un código fuente correctamente escrito (sin errores de compilación)...",
     "No significa que funcione según lo deseado, porque no se realiza análisis semántico",
     ["Garantiza que el programa hace lo que se pide", "Se corrige solo al ejecutarse"],
     "Por eso son necesarias las pruebas."),

    ("Lenguajes de programación",
     "Si no existen errores en el análisis léxico y sintáctico, se genera...",
     "El código objeto correspondiente",
     ["El código fuente", "La especificación de requisitos"],
     "Es un binario no ejecutable."),

    ("Lenguajes de programación",
     "Ejemplos de lenguajes compilados son...",
     "C y C++",
     ["PHP y JavaScript", "HTML y XML"],
     "PHP y JavaScript son interpretados."),

    ("Lenguajes de programación",
     "La principal ventaja y desventaja de los lenguajes compilados son...",
     "Ejecución muy eficiente; hay que compilar cada vez que se modifica el código fuente",
     ["El código se interpreta directamente; la ejecución es menos eficiente", "Son fáciles de aprender; no tienen documentación"],
     "En los interpretados es al revés."),

    ("Lenguajes de programación",
     "Ejemplos de lenguajes interpretados son...",
     "PHP y JavaScript",
     ["C y C++", "Ensamblador y C"],
     "Se interpretan directamente sin compilar."),

    ("Lenguajes de programación",
     "La principal ventaja y desventaja de los lenguajes interpretados son...",
     "El código fuente se interpreta directamente; la ejecución es menos eficiente",
     ["Ejecución muy eficiente; hay que compilar cada vez que se modifica el código", "Producen código nativo; no son portables"],
     "En los compilados es al revés."),

    ("Lenguajes de programación",
     "Java es un lenguaje...",
     "Compilado e interpretado",
     ["Solo compilado", "Solo interpretado"],
     "Se compila a bytecode y después se interpreta."),

    ("Lenguajes de programación",
     "El bytecode de Java es...",
     "Un código binario intermedio destinado a la máquina virtual de Java",
     ["Un código fuente legible", "Un código objeto nativo del procesador"],
     "Después este bytecode se interpreta para ejecutarlo."),

    ("Lenguajes de programación",
     "Una ventaja y una desventaja de Java son...",
     "Es estructurado, orientado a objetos y tiene buena documentación; es menos eficiente que los lenguajes compilados",
     ["Es muy eficiente; es difícil de aprender", "No necesita máquina virtual; tiene poca documentación"],
     "También tiene una gran base de usuarios."),

    ("Lenguajes de programación",
     "Los lenguajes declarativos...",
     "Indican el resultado a obtener sin especificar los pasos",
     ["Indican los pasos a seguir para obtener un resultado", "Solo existen en el nivel de ensamblador"],
     "Los imperativos indican los pasos a seguir."),

    ("Lenguajes de programación",
     "SQL es un lenguaje declarativo de tipo...",
     "Algebraico (utiliza sentencias)",
     ["Lógico (utiliza reglas)", "Funcional (utiliza funciones)"],
     "Prolog es lógico; Lisp y Haskell son funcionales."),

    ("Lenguajes de programación",
     "Entre los lenguajes imperativos, C es de tipo...",
     "Estructurado (Java es orientado a objetos y C++ y JavaScript, multiparadigma)",
     ["Orientado a objetos", "Lógico"],
     "Los orientados a objetos son también estructurados."),

    ("Lenguajes de programación",
     "Según el nivel de abstracción, el ensamblador es de...",
     "Bajo nivel (C es de medio nivel y C++ y Java de alto nivel)",
     ["Medio nivel", "Alto nivel"],
     "Cuanto más alto el nivel, más cerca del lenguaje humano."),

    ("Lenguajes de programación",
     "La evolución de los lenguajes de programación es...",
     "Código binario, ensamblador, lenguajes estructurados y lenguajes orientados a objetos",
     ["Lenguajes orientados a objetos, estructurados, ensamblador y código binario", "Ensamblador, código binario, orientados a objetos y estructurados"],
     "Cada paso se acerca más al lenguaje humano."),

    ("Lenguajes de programación",
     "¿Cuál de estos es un criterio para seleccionar un lenguaje de programación?",
     "La portabilidad (junto a campo de aplicación, experiencia previa, documentación, herramientas...)",
     ["El color del logotipo del lenguaje", "El número de letras de su nombre"],
     "Otros criterios: base de usuarios, reusabilidad e imposición del cliente."),

    # ------------------------------------------------------------------
    # ESCENARIOS
    # ------------------------------------------------------------------
    ("Escenarios",
     "El cliente no tiene claros los requisitos y quiere ver algo funcionando para poder refinarlos. El modelo más adecuado es...",
     "Construcción de prototipos",
     ["Cascada", "Modelo en V"],
     "El prototipo se crea en el análisis y el cliente lo prueba."),

    ("Escenarios",
     "Se quiere un modelo donde cada fase del lado izquierdo (análisis, diseño...) tenga su correspondiente validación o verificación en el lado derecho. Es el modelo...",
     "En V",
     ["En cascada", "En espiral"],
     "Validar y verificar enlazan las fases de definición con las de pruebas y operación."),

    ("Escenarios",
     "Un proyecto repite en cada vuelta planificación, análisis de riesgos, ingeniería y evaluación del cliente. Es el modelo...",
     "En espiral",
     ["En cascada", "Kanban"],
     "Desarrollado por Boehm en 1988."),

    ("Escenarios",
     "Un equipo trabaja en sprints de 2 semanas con un Product Owner, un Scrum Master y reuniones diarias de 15 minutos. Usa...",
     "Scrum",
     ["Kanban", "Modelo en V"],
     "Cada sprint termina con un incremento utilizable."),

    ("Metodologías ágiles",
     "Las metodologías ágiles más conocidas son...",
     "Kanban, Scrum y XP (eXtreme Programming)",
     ["Cascada, V y espiral", "Prototipos rápidos, evolutivos y desechables"],
     "Se trabaja con iteraciones cortas y equipos auto-organizados."),

    ("Ciclo de vida: fases",
     "El resultado de la fase de mantenimiento son...",
     "Informes de errores y control de cambios",
     ["Módulos utilizables", "El documento de arquitectura del software"],
     "Durante la explotación es necesario realizar cambios ocasionales, rehaciendo parte del trabajo de las fases previas."),
]
