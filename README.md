# Cap-illita ⛪

Itinerario interactivo de Semana Santa en Málaga. Aplicación PWA con soporte para iOS, Android y navegadores web.

## Características

- ✅ **PWA (Progressive Web App)** - Funciona como app nativa en móviles
- ✅ **Mobile-First** - Diseño optimizado para dispositivos móviles
- ✅ **Offline-First** - Service Worker para funcionamiento sin conexión
- ✅ **Multiplataforma** - iOS, Android y Web con un único código
- ✅ **Lit + TypeScript** - Framework ligero y moderno
- ✅ **Estructurado en componentes** - Componentes reutilizables y mantenibles

## Estructura del Proyecto

```
capp-illita/
├── src/
│   ├── main.ts                    # Componente raíz (app-root)
│   ├── service-worker.ts          # Service Worker para offline
│   └── components/
│       ├── app-header.ts          # Encabezado de la app
│       ├── year-selector.ts       # Selector de año
│       ├── city-selector.ts       # Selector de ciudad
│       ├── day-viewer.ts          # Visor de día
│       └── day-navigation.ts      # Navegación entre días
├── public/
│   ├── manifest.json              # Configuración PWA
│   └── data/
│       └── 2026/
│           └── malaga/
│               └── semana-santa.json
├── index.html                      # HTML principal
├── vite.config.ts                  # Configuración Vite + PWA
├── tsconfig.json                   # Configuración TypeScript
└── package.json                    # Dependencias

```

## Instalación

```bash
cd capp-illita
npm install
```

## Desarrollo

```bash
npm run dev
```

La aplicación se abrirá automáticamente en http://localhost:5173

## Build para Producción

```bash
npm run build
```

Los archivos compilados estarán en la carpeta `dist/`.

## Datos

Los datos se encuentran en `public/data/` organizados por:
- **Año**: Carpeta con el año (ej: 2026)
- **Ciudad**: Subcarpeta con el nombre de la ciudad (ej: malaga)
- **JSON**: Archivo `semana-santa.json` con la información

### Estructura del JSON

```json
{
  "year": 2026,
  "city": "Málaga",
  "days": [
    {
      "day": 1,
      "date": "Lunes, 30 de Marzo",
      "cofradia": [
        {
          "name": "Nombre de la Cofradía",
          "route": "Descripción del recorrido",
          "times": ["19:00", "20:30"]
        }
      ]
    }
  ]
}
```

## Instalación en Dispositivos

### Android
1. Abre la aplicación en Chrome
2. Toca el menú (⋮) > "Instalar app"
3. La app se añadirá a la pantalla de inicio

### iOS (con iOS 16.4+)
1. Abre en Safari
2. Comparte (↗️) > "Añadir a pantalla de inicio"
3. Se crea un icono en la pantalla

### Web
Accede simplemente a la URL en cualquier navegador moderno.

## Características de la PWA

- **Soporte Offline**: Funciona sin conexión a internet
- **Actualizaciones Automáticas**: El Service Worker se actualiza automáticamente
- **Instalable**: Se puede instalar como app nativa
- **Responsive**: Se adapta a cualquier tamaño de pantalla
- **Rápido**: Carga instantánea con caché

## Tecnologías

- **Lit** - Framework ligero para componentes Web
- **Vite** - Bundler moderno y rápido
- **TypeScript** - Tipado estático
- **PWA** - Progressive Web App
- **Service Workers** - Soporte offline

## Licencia

Código abierto. Datos públicos de la Cofradías de Málaga.
