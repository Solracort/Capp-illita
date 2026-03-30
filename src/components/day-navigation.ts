import { LitElement, html, css } from 'lit';
import { customElement, property, state } from 'lit/decorators.js';

@customElement('day-navigation')
class DayNavigation extends LitElement {
  static styles = css`
    :host {
      display: block;
      background: white;
      box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
    }

    .nav-container {
      max-width: 768px;
      margin: 0 auto;
      padding: 1.5rem;
      display: grid;
      grid-template-columns: 1fr 1fr 1fr;
      gap: 1rem;
      align-items: center;
    }

    .nav-btn {
      padding: 1rem;
      background: #6a0572;
      color: white;
      border: none;
      border-radius: 8px;
      font-size: 1rem;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.3s ease;
      box-shadow: 0 2px 4px rgba(106, 5, 114, 0.3);
    }

    .nav-btn:active {
      transform: scale(0.95);
      box-shadow: 0 1px 2px rgba(106, 5, 114, 0.3);
    }

    .nav-btn:disabled {
      opacity: 0.5;
      cursor: not-allowed;
    }

    .day-indicator {
      text-align: center;
      font-size: 0.95rem;
      color: #666;
      font-weight: 500;
    }

    .day-number {
      font-size: 1.5rem;
      font-weight: 700;
      color: #6a0572;
    }

    @media (max-width: 480px) {
      .nav-container {
        grid-template-columns: auto 1fr auto;
        padding: 1rem;
        gap: 0.75rem;
      }

      .nav-btn {
        padding: 0.875rem;
        font-size: 0.9rem;
      }

      .day-indicator {
        font-size: 0.85rem;
      }

      .day-number {
        font-size: 1.25rem;
      }
    }
  `;

  @property({ type: Number })
  declare currentDay: number;

  @property({ type: Number })
  declare year: number | null;

  @property({ type: String })
  declare city: string | null;

  @state() declare totalDays: number;

  constructor() {
    super();
    this.currentDay = 1;
    this.year = null;
    this.city = null;
    this.totalDays = 7;
  }

  async connectedCallback() {
    super.connectedCallback();
    await this.loadTotalDays();
  }

  updated(changedProperties: Map<string, unknown>) {
    // Solo cargar datos si cambian year o city
    if (changedProperties.has('year') || changedProperties.has('city')) {
      this.loadTotalDays();
    }
  }

  private async loadTotalDays() {
    if (!this.year || !this.city) return;

    try {
      const response = await fetch(`/data/${this.year}/${this.city}/semana-santa.json`);
      const data = await response.json();
      this.totalDays = data.days?.length || 7;
    } catch (error) {
      console.error('Error loading total days:', error);
      this.totalDays = 7;
    }
  }

  private goToPrevious() {
    if (this.currentDay > 1) {
      this.dispatchEvent(new CustomEvent('next', { detail: this.currentDay - 1 }));
    } else {
      this.dispatchEvent(new Event('prev'));
    }
  }

  private goToNext() {
    if (this.currentDay < this.totalDays) {
      this.dispatchEvent(new CustomEvent('next', { detail: this.currentDay + 1 }));
    }
  }

  render() {
    const isPrevDisabled = this.currentDay === 1;
    const isNextDisabled = this.currentDay >= this.totalDays;

    return html`
      <div class="nav-container">
        <button
          class="nav-btn"
          @click=${() => this.goToPrevious()}
          ?disabled=${isPrevDisabled}
        >
          ← ${this.currentDay === 1 ? 'Atrás' : 'Anterior'}
        </button>

        <div class="day-indicator">
          <div class="day-number">${this.currentDay}/${this.totalDays}</div>
          <div>Día</div>
        </div>

        <button
          class="nav-btn"
          @click=${() => this.goToNext()}
          ?disabled=${isNextDisabled}
        >
          ${this.currentDay >= this.totalDays ? 'Fin' : 'Siguiente'} →
        </button>
      </div>
    `;
  }
}

declare global {
  interface HTMLElementTagNameMap {
    'day-navigation': DayNavigation;
  }
}
