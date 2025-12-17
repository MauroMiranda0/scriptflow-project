# Reporte Generado

### 📄 f3-arquitectura-informacion/artefactos/sitemap-estructura.json
```json
{
  "proyecto": "Landing Page - Portafolio Ingeniero Web",
  "fase": "F3. Arquitectura de Información",
  "agente": "El Arquitecto del Esqueleto",
  "fecha": "2025",
  "version": "1.0",
  "introduccion": "Este documento define la estructura de información, navegación y organización de contenido para la landing page del portafolio. Traduce los requisitos funcionales del Agente 2 en un modelo navegable y jerárquico, optimizado para los diferentes actores y sus objetivos. Sirve como plano maestro para el Agente 4 (El Diseñador de Interfaces).",
  "modelo_de_navegacion": {
    "tipo": "Single Page Application (SPA) con Navegación por Anclas",
    "justificacion": "Alinea con el alcance inicial (landing page de una sola página), optimiza la velocidad de percepción, simplifica el hosting y es ideal para presentar un flujo narrativo lineal controlado. Se complementa con enlaces externos a demos y GitHub.",
    "elementos_navegacion_global": [
      {
        "id": "nav-header",
        "tipo": "Header Fijo",
        "contenido": [
          {
            "elemento": "Logo / Iniciales",
            "enlace": "#hero",
            "rol": "Identidad de marca, retorno al inicio."
          },
          {
            "elemento": "Menú Principal",
            "items": [
              { "texto": "Inicio", "enlace": "#hero", "icono": "home" },
              { "texto": "Sobre mí", "enlace": "#about", "icono": "user" },
              { "texto": "Habilidades", "enlace": "#skills", "icono": "code" },
              { "texto": "Proyectos", "enlace": "#projects", "icono": "briefcase" },
              { "texto": "Contacto", "enlace": "#contact", "icono": "mail" }
            ],
            "rol": "Navegación primaria entre secciones. Responsivo (hamburger menu en móvil)."
          }
        ]
      },
      {
        "id": "nav-footer",
        "tipo": "Footer",
        "contenido": [
          {
            "elemento": "Enlaces a Redes",
            "items": [
              { "texto": "GitHub", "enlace": "https://github.com/usuario", "icono": "github", "externo": true },
              { "texto": "LinkedIn", "enlace": "https://linkedin.com/in/usuario", "icono": "linkedin", "externo": true },
              { "texto": "Twitter/X", "enlace": "https://x.com/usuario", "icono": "twitter", "externo": true }
            ],
            "rol": "Conectar perfiles profesionales externos."
          },
          {
            "elemento": "Aviso Legal",
            "items": [
              { "texto": "© [Año] [Nombre]. Todos los derechos reservados.", "enlace": null },
              { "texto": "Política de Privacidad", "enlace": "/privacy", "pagina_independiente": true }
            ],
            "rol": "Legalidad y confianza."
          }
        ]
      }
    ]
  },
  "jerarquia_de_contenido": {
    "secciones_principales": [
      {
        "id": "hero",
        "nombre": "Hero / Portada",
        "objetivo_principal": "Captar atención inmediata y comunicar valor propositivo único.",
        "actores_objetivo": ["Todos"],
        "contenido_prioritario": [
          "Nombre completo",
          "Título profesional destacado (ej: 'Ingeniero Web Full-Stack')",
          "Tagline o valor propositivo (1-2 frases)",
          "Llamado a la Acción (CTA) principal (ej: 'Ver mis proyectos' → enlace a #projects)",
          "Imagen de perfil o elemento visual distintivo"
        ],
        "requisitos_asociados": ["RF-01", "RF-05", "RF-06"]
      },
      {
        "id": "about",
        "nombre": "Sobre Mí / Bio",
        "objetivo_principal": "Construir conexión humana y credibilidad a través de la narrativa personal-profesional.",
        "actores_objetivo": ["Cliente Potencial", "Reclutador (fit cultural)"],
        "contenido_prioritario": [
          "Título de sección (ej: 'Un poco sobre mí')",
          "Narrativa de 2-3 párrafos: trayectoria, pasión, filosofía de trabajo.",
          "Puntos clave o valores (ej: 'Enfocado en performance', 'Apasionado por UX')",
          "Indicador de disponibilidad (ej: 'Actualmente abierto a nuevas oportunidades')"
        ],
        "requisitos_asociados": ["RF-01", "RF-05"]
      },
      {
        "id": "skills",
        "nombre": "Habilidades & Tecnologías",
        "objetivo_principal": "Permitir un escaneo rápido y evaluación de competencias técnicas.",
        "actores_objetivo": ["Reclutador", "Cliente Potencial", "Colega"],
        "contenido_prioritario": [
          "Título de sección",
          "Introducción breve (opcional)",
          "Categorías (ej: Frontend, Backend, Herramientas, DevOps)",
          "Lista de tecnologías por categoría (cada una con icono y nombre)",
          "Nivel de competencia (visual opcional: barras, etiquetas 'Avanzado', 'Intermedio')"
        ],
        "estructura_interna": "Grid o lista organizada por categorías.",
        "requisitos_asociados": ["RF-02"]
      },
      {
        "id": "projects",
        "nombre": "Proyectos Destacados",
        "objetivo_principal": "Demostrar experiencia tangible y resultados a través de casos de estudio concretos.",
        "actores_objetivo": ["Todos"],
        "contenido_prioritario": [
          "Título de sección",
          "Introducción que invite a explorar.",
          "Galería de 3-6 proyectos destacados (tarjetas en grid)"
        ],
        "estructura_interna": {
          "nivel": "Tarjeta de Proyecto (vista resumen)",
          "contenido": [
            "Imagen principal / captura de pantalla",
            "Título del proyecto",
            "Descripción breve (1-2 frases, hook)",
            "Badges o lista condensada de tecnologías clave",
            "Botones/Enlaces: 'Ver Detalles' (modal/expand) y/o 'Demo' / 'Código' (externos)"
          ]
        },
        "estructura_profundidad": {
          "nivel": "Vista Detallada (Modal o Página Independiente)",
          "disparador": "Click en 'Ver Detalles' o en la tarjeta.",
          "contenido": [
            "Título",
            "Imágenes adicionales / galería",
            "Contexto / El Problema",
            "La Solución / Mi Rol",
            "Tecnologías utilizadas (lista completa)",
            "Desafíos y aprendizajes clave",
            "Enlaces: Demo en vivo, Repositorio de código (GitHub)",
            "Botón para cerrar/volver"
          ]
        },
        "filtros_opcionales": ["Por tecnología", "Por tipo (Frontend/Backend/Full-Stack)"],
        "requisitos_asociados": ["RF-03", "RF-07"]
      },
      {
        "id": "github",
        "nombre": "Actividad en GitHub",
        "objetivo_principal": "Mostrar actividad reciente y calidad del código a pares y reclutadores técnicos.",
        "actores_objetivo": ["Colega", "Reclutador Técnico"],
        "contenido_prioritario": [
          "Título de sección (ej: 'Código en Acción')",
          "Componente que consume API de GitHub",
          "Lista de últimos repositorios actualizados o 'pinneados' (4-6)",
          "Por repositorio: Nombre, Descripción, Lenguaje principal, Estrellas, Enlace externo"
        ],
        "ubicacion_relativa": "Puede ser una subsección dentro de 'Proyectos' o una sección independiente después de ella.",
        "requisitos_asociados": ["RF-04"]
      },
      {
        "id": "contact",
        "nombre": "Contacto",
        "objetivo_principal": "Facilitar y motivar el inicio de una conversación profesional.",
        "actores_objetivo": ["Reclutador", "Cliente Potencial"],
        "contenido_prioritario": [
          "Título de sección",
          "Mensaje invitatorio (ej: 'Hablemos de tu próximo proyecto')",
          "Formulario de contacto con campos: Nombre, Email, Asunto, Mensaje",
          "Botón de envío con estados (cargando, éxito, error)",
          "Información de contacto alternativa: Email profesional",
          "Recordatorio de enlaces a redes sociales (repetidos desde el footer)"
        ],
        "requisitos_asociados": ["RF-05", "RF-06"]
      }
    ],
    "orden_recomendado": ["hero", "about", "skills", "projects", "github", "contact"],
    "justificacion_orden": "Sigue un journey narrativo lógico: presentación (hero) → conexión humana (about) → validación de habilidades (skills) → evidencia concreta (projects, github) → llamado a la acción (contact)."
  },
  "taxonomias_y_metadata": {
    "tecnologias": {
      "proposito": "Clasificar proyectos y habilidades para filtrado y escaneo.",
      "estructura": "Lista plana con categorías asociadas (ej: 'React' → categoría: 'Frontend').",
      "atributos_por_tecnologia": ["Nombre", "Icono/Logo", "Categoría", "Nivel (opcional)"]
    },
    "proyectos": {
      "proposito": "Estructurar la información de cada caso de estudio.",
      "campos": [
        "id",
        "titulo",
        "descripcion_corta",
        "descripcion_larga",
        "imagen_principal",
        "imagenes_secundarias",
        "tecnologias",
        "enlace_demo",
        "enlace_codigo",
        "fecha",
        "cliente_tipo (opcional)",
        "categoria (ej: 'Full-Stack', 'Frontend')"
      ]
    }
  },
  "flujos_de_usuario_prioritarios": [
    {
      "nombre": "Flujo del Reclutador (Evaluación Rápida)",
      "actor": "Reclutador / Headhunter",
      "pasos": [
        "1. Llega a #hero: ve nombre, título y tagline. Evalúa primera impresión.",
        "2. Salta a #skills: escanea tecnologías buscando matches con la vacante.",
        "3. Navega a #projects: abre 1-2 proyectos que parezcan relevantes. Lee contexto y ve tecnologías aplicadas.",
        "4. (Opcional) Revisa #github para evaluar actividad y calidad de código.",
        "5. Va a #contact: copia email o usa el formulario para contactar."
      ],
      "objetivo_arquitectura": "Permitir que este flujo se complete en < 2 minutos, con información crítica visible sin scroll excesivo."
    },
    {
      "nombre": "Flujo del Cliente Potencial (Validación de Confianza)",
      "actor": "Cliente Potencial / Empresa",
      "pasos": [
        "1. Llega a #hero: identifica el servicio (ingeniería web).",
        "2. Lee #about: busca señales de confiabilidad, filosofía de trabajo.",
        "3. Explora #projects en profundidad: busca proyectos similares al suyo. Lee 'Contexto' y 'Solución'.",
        "4. Verifica #contact: asegura que haya un canal de comunicación claro.",
        "5. Envía mensaje a través del formulario."
      ],
      "objetivo_arquitectura": "Guiar hacia proyectos relevantes y facilitar el contacto después de construir confianza."
    }
  ],
  "lineamientos_para_UX": [
    "La navegación principal (header) debe estar siempre visible durante el scroll para permitir saltos entre secciones.",
    "Cada sección debe tener un punto de referencia visual claro (titulo distintivo, cambio de fondo sutil).",
    "Los CTAs deben ser visualmente consistentes y ubicados en puntos de decisión lógicos (final de sección 'projects', en 'hero').",
    "La transición entre la vista resumen y detalle de un proyecto debe ser fluida (modal, slide) sin perder el contexto de la página.",
    "En móvil, priorizar la verticalidad y la legibilidad, convirtiendo grids en listas apiladas si es necesario."
  ],
  "entregables_para_agente_4": [
    "Este documento de sitemap y estructura.",
    "Recomendación: Bocetos de wireframes de baja fidelidad que reflejen esta jerarquía para cada breakpoint (móvil, escritorio).",
    "Especificación de los componentes clave: Tarjeta de Proyecto, Modal de Detalle, Formulario de Contacto, Lista de Habilidades.",
    "Mapa de los flujos de usuario priorizados para guiar el diseño de interacción."
  ]
}
```

---

