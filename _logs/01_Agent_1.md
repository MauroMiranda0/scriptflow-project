# Reporte Generado

### 📄 f1-descubrimiento/artefactos/mapa-conceptual-dominio.json
```json
{
  "proyecto": "Landing Page - Portafolio Ingeniero Web",
  "fase": "F1. Descubrimiento",
  "agente": "El Cartógrafo Conceptual",
  "fecha": "2025",
  "version": "1.0",
  "dominio": {
    "nombre": "Portafolio Profesional Digital",
    "descripcion": "Espacio digital unificado que presenta la identidad, habilidades, experiencia y proyectos de un ingeniero web, con el objetivo de atraer oportunidades laborales, colaboraciones o clientes.",
    "metafóra_cartografica": "Territorio de la Marca Personal Técnica"
  },
  "actores_principales": [
    {
      "nombre": "Ingeniero Web (Propietario)",
      "rol": "Protagonista / Creador",
      "objetivos": [
        "Mostrar competencia técnica y experiencia",
        "Construir credibilidad y autoridad",
        "Generar leads (empleo, freelance, consultoría)",
        "Centralizar su presencia profesional en línea"
      ],
      "dolores": [
        "Dispersión de proyectos en múltiples plataformas",
        "Dificultad para comunicar valor de forma clara y atractiva",
        "Falta de un hub controlado que refleje su evolución profesional"
      ]
    },
    {
      "nombre": "Reclutador / Headhunter",
      "rol": "Explorador / Evaluador",
      "objetivos": [
        "Evaluar habilidades técnicas rápidamente",
        "Verificar experiencia y resultados concretos",
        "Evaluar fit cultural y de comunicación",
        "Contactar de forma sencilla"
      ],
      "dolores": [
        "Portafolios desactualizados o de difícil navegación",
        "Falta de contexto en los proyectos (qué, cómo, por qué)",
        "Incapacidad de juzgar la calidad del código o proceso"
      ]
    },
    {
      "nombre": "Cliente Potencial / Empresa",
      "rol": "Comprador / Solucionador de Problemas",
      "objetivos": [
        "Encontrar un profesional que resuelva su necesidad específica",
        "Evaluar expertise en tecnologías relevantes para su proyecto",
        "Entender metodología de trabajo y comunicación",
        "Obtener confianza para iniciar una conversación"
      ],
      "dolores": [
        "Incertidumbre sobre las capacidades reales del profesional",
        "Dificultad para comparar propuestas de valor",
        "Miedo a comprometerse sin ver ejemplos de trabajo similar"
      ]
    },
    {
      "nombre": "Colega / Comunidad Técnica",
      "rol": "Par / Conector",
      "objetivos": [
        "Aprender de enfoques y soluciones técnicas",
        "Identificar posibles colaboradores",
        "Compartir y discutir trabajo"
      ],
      "dolores": [
        "Portafolios que solo muestran el resultado final, no el proceso",
        "Falta de detalles técnicos profundos"
      ]
    }
  ],
  "conceptos_nucleares": {
    "Marca_Personal_Tecnica": {
      "definicion": "La síntesis única de habilidades, experiencia, valores y estilo de comunicación del ingeniero.",
      "subconceptos": ["Bio/Narrativa", "Valor Propuesto Único", "Tono de Voz", "Estética Visual"]
    },
    "Evidencia_de_Habilidad": {
      "definicion": "Artefactos tangibles que demuestran competencia y resultados.",
      "subconceptos": ["Proyectos Destacados", "Estudios de Caso", "Código Abierto (GitHub)", "Métricas de Impacto"]
    },
    "Arquitectura_de_Informacion_Portafolio": {
      "definicion": "La estructura lógica y de navegación que organiza el contenido para distintos actores.",
      "subconceptos": ["Jerarquía de Contenido", "Flujos de Usuario", "Puntos de Conversión", "Accesibilidad"]
    },
    "Conversión_Profesional": {
      "definicion": "El proceso guiado que lleva a un visitante a convertirse en un contacto o oportunidad.",
      "subconceptos": ["Llamados a la Acción (CTA)", "Formas de Contacto", "Testimonios/Endosos", "Disponibilidad"]
    }
  },
  "relaciones_conceptuales": [
    "La 'Marca_Personal_Tecnica' se valida y construye mediante 'Evidencia_de_Habilidad'.",
    "La 'Arquitectura_de_Informacion_Portafolio' debe optimizar el camino hacia la 'Conversión_Profesional' para cada 'actor_principal'.",
    "Los 'Proyectos Destacados' (subconcepto de Evidencia) son el núcleo de la 'Evidencia_de_Habilidad'."
  ],
  "alcance_inicial": {
    "dentro_de_alcance": [
      "Landing page responsiva de una sola página (SPA) o con navegación suave",
      "Secciones: Hero, Bio/Narrativa, Habilidades/Tecnologías, Proyectos Destacados, Contacto",
      "Cada proyecto debe incluir: título, imagen/video, descripción, tecnologías usadas, enlace a demo y/o código",
      "Integración con GitHub para mostrar actividad reciente o repositorios destacados",
      "Formulario de contacto y enlaces a redes profesionales (LinkedIn, Twitter)",
      "Hosting en plataforma moderna (Vercel, Netlify, Cloudflare Pages)",
      "Diseño que refleje la marca personal (limpio, técnico, moderno)"
    ],
    "fuera_de_alcance": [
      "Sistema de blog o CMS complejo",
      "Panel de administración para el propietario",
      "Funcionalidades de e-commerce",
      "Base de datos de usuarios",
      "Desarrollo de aplicaciones web completas mostradas en el portafolio (solo enlaces)"
    ]
  },
  "riesgos_identificados": [
    {
      "riesgo": "Sobrecarga de información o proyectos mal curados.",
      "impacto": "Alto",
      "mitigacion": "Definir criterios claros de selección para 'Proyectos Destacados' (impacto, complejidad, relevancia)."
    },
    {
      "riesgo": "Diseño genérico que no destaca la marca personal.",
      "impacto": "Medio",
      "mitigacion": "Invertir en F2 (Arquitecto de Experiencia) para definir una identidad visual única."
    },
    {
      "riesgo": "Falta de contexto en los proyectos (solo imágenes sin explicación).",
      "impacto": "Alto",
      "mitigacion": "Estructurar la narrativa de cada proyecto: problema, solución, tecnologías, resultado."
    }
  ],
  "oportunidades": [
    "Usar la landing page como demostración de habilidades en sí misma (performance, SEO, accesibilidad, código limpio).",
    "Incluir un modo 'detalle técnico' para proyectos, accesible para colegas, que hable de arquitectura, decisiones y desafíos.",
    "Preparar la base para futuras integraciones (ej: blog técnico, newsletter) si la estrategia de contenido evoluciona."
  ],
  "preguntas_clave_para_F2": [
    "¿Cuál debe ser la jerarquía visual y el journey principal del usuario (reclutador vs. cliente)?",
    "¿Cómo balanceamos la estética 'impresionante' con la velocidad de carga y el performance SEO?",
    "¿Qué componentes de diseño interactivo (hover effects, micro-animaciones) reforzarán la marca de 'ingeniero web'?"
  ]
}
```

---

