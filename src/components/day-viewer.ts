import { LitElement, html, css } from 'lit';
import { customElement, property, state } from 'lit/decorators.js';

interface CofradeInfo {
  name: string;
  route: string;
  times?: string[];
  hours?: { label: string; time: string }[];
}

interface DayData {
  day: number;
  date: string;
  cofradia: CofradeInfo[];
}

@customElement('day-viewer')
class DayViewer extends LitElement {
  static styles = css`
    :host {
      display: block;
      padding: 2rem 1rem 0 1rem;
      color: #333;
    }

    .day-container {
      max-width: 768px;
      margin: 0 auto;
      padding-bottom: 6rem;
    }

    .day-header {
      background: white;
      padding: 2rem 1.5rem;
      border-radius: 12px;
      margin-bottom: 1.5rem;
      box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
      position: sticky;
      top: 0;
      z-index: 10;
    }

    .day-title {
      font-size: 1.75rem;
      font-weight: 700;
      color: #6a0572;
      margin: 0;
    }

    .day-date {
      font-size: 0.95rem;
      color: #666;
      margin-top: 0.5rem;
    }

    .cofradias {
      display: flex;
      flex-direction: column;
      gap: 1.5rem;
    }

    .cofradia-card {
      background: white;
      border-left: 5px solid #6a0572;
      padding: 1.5rem;
      border-radius: 8px;
      box-shadow: 0 2px 4px rgba(0, 0, 0, 0.08);
      transition: transform 0.2s ease;
    }

    .cofradia-card:active {
      transform: translateX(2px);
    }

    .cofradia-name {
      font-size: 1.1rem;
      font-weight: 600;
      color: #6a0572;
      margin: 0 0 1rem 0;
    }

    .route-info {
      margin-bottom: 1rem;
    }

    .route-label {
      font-size: 0.85rem;
      color: #999;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      font-weight: 600;
    }

    .route-text {
      font-size: 0.95rem;
      color: #333;
      margin-top: 0.3rem;
      line-height: 1.4;
    }

    .times-label {
      font-size: 0.85rem;
      color: #999;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      font-weight: 600;
      margin-top: 0.5rem;
    }

    .times-list {
      list-style: none;
      margin: 0.5rem 0 0 0;
      padding: 0;
    }

    .time-item {
      font-size: 0.95rem;
      color: #333;
      padding: 0.35rem 0 0.35rem 1.5rem;
      position: relative;
    }

    .time-item:before {
      content: "🕐";
      position: absolute;
      left: 0;
    }

    .time-label {
      font-weight: 600;
      color: #6a0572;
      display: inline-block;
      min-width: 100px;
    }

    .empty-state {
      text-align: center;
      padding: 2rem;
      color: #999;
    }

    .empty-state-icon {
      font-size: 3rem;
      margin-bottom: 1rem;
    }

    @media (max-width: 480px) {
      :host {
        padding: 1.5rem 1rem 0 1rem;
      }

      .day-header {
        padding: 1.5rem 1rem;
      }

      .day-title {
        font-size: 1.5rem;
      }

      .cofradia-card {
        padding: 1.25rem;
      }
    }
  `;

  @property({ type: Number })
  declare year: number | null;

  @property({ type: String })
  declare city: string | null;

  @property({ type: Number })
  declare day: number;

  @state() declare dayData: DayData | null;
  @state() declare loading: boolean;

  constructor() {
    super();
    this.year = null;
    this.city = null;
    this.day = 1;
    this.dayData = null;
    this.loading = true;
  }

  async connectedCallback() {
    super.connectedCallback();
    await this.loadDayData();
  }

  updated(changedProperties: Map<string, unknown>) {
    // Solo cargar datos si cambian year, city o day
    if (changedProperties.has('year') || changedProperties.has('city') || changedProperties.has('day')) {
      this.loadDayData();
    }
  }

  private async loadDayData() {
    if (!this.year || !this.city) return;

    this.loading = true;
    try {
      const response = await fetch(`/data/${this.year}/${this.city}/semana-santa.json`);
      const data = await response.json();
      this.dayData = data.days.find((d: DayData) => d.day === this.day) || null;
    } catch (error) {
      console.error('Error loading day data:', error);
      this.dayData = null;
    } finally {
      this.loading = false;
    }
  }

  render() {
    if (this.loading) {
      return html`
        <div class="day-container">
          <div class="empty-state">
            <div class="empty-state-icon">⏳</div>
            <p>Cargando...</p>
          </div>
        </div>
      `;
    }

    if (!this.dayData) {
      return html`
        <div class="day-container">
          <div class="empty-state">
            <div class="empty-state-icon">�</div>
            <p>No hay procesiones este día</p>
            <p style="font-size: 0.85rem; color: #999; margin-top: 0.5rem;">Puedes navegar a otros días para ver el itinerario</p>
          </div>
        </div>
      `;
    }

    return html`
      <div class="day-container">
        <div class="day-header">
          <h2 class="day-title">📅 ${this.dayData.date}</h2>
          <p class="day-date">Día ${this.dayData.day}</p>
        </div>

        ${this.dayData.cofradia.length > 0
          ? html`
              <div class="cofradias">
                ${this.dayData.cofradia.map(
                  cofradia => html`
                    <div class="cofradia-card">
                      <h3 class="cofradia-name">${cofradia.name}</h3>
                      ${cofradia.route
                        ? html`
                            <div class="route-info">
                              <div class="route-label">Recorrido</div>
                              <div class="route-text">${cofradia.route}</div>
                            </div>
                          `
                        : ''}
                      ${cofradia.hours && cofradia.hours.length > 0
                        ? html`
                            <div class="times-label">Horarios</div>
                            <ul class="times-list">
                              ${cofradia.hours.map(hour => html`
                                <li class="time-item">
                                  <span class="time-label">${hour.label}</span>: ${hour.time}
                                </li>
                              `)}
                            </ul>
                          `
                        : cofradia.times && cofradia.times.length > 0
                        ? html`
                            <div class="times-label">Horarios</div>
                            <ul class="times-list">
                              ${cofradia.times.map(time => html`<li class="time-item">${time}</li>`)}
                            </ul>
                          `
                        : ''}
                    </div>
                  `
                )}
              </div>
            `
          : html`
              <div class="empty-state">
                <div class="empty-state-icon">�️</div>
                <p>No hay procesiones programadas</p>
                <p style="font-size: 0.85rem; color: #999; margin-top: 0.5rem;">${this.dayData.date}</p>
              </div>
            `
        }
      </div>
    `;
  }
}

declare global {
  interface HTMLElementTagNameMap {
    'day-viewer': DayViewer;
  }
}
