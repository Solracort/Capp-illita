import { LitElement, html, css } from 'lit';
import { customElement, property } from 'lit/decorators.js';

@customElement('city-selector')
class CitySelector extends LitElement {
  static styles = css`
    :host {
      display: block;
      padding: 2rem 1rem;
    }

    .city-container {
      max-width: 768px;
      margin: 0 auto;
    }

    .title {
      font-size: 1.5rem;
      font-weight: 600;
      color: white;
      margin-bottom: 2rem;
      text-align: center;
    }

    .cities-list {
      display: flex;
      flex-direction: column;
      gap: 1rem;
    }

    .city-btn {
      padding: 1.5rem;
      background: white;
      border: 2px solid #6a0572;
      border-radius: 12px;
      font-size: 1.1rem;
      font-weight: 500;
      cursor: pointer;
      color: #6a0572;
      transition: all 0.3s ease;
      box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
      text-align: left;
    }

    .city-btn:hover,
    .city-btn:active {
      background: #6a0572;
      color: white;
      transform: translateX(4px);
      box-shadow: 0 6px 12px rgba(106, 5, 114, 0.3);
    }

    .icon {
      margin-right: 0.75rem;
      font-size: 1.25rem;
    }

    @media (max-width: 480px) {
      :host {
        padding: 1.5rem 1rem;
      }

      .title {
        font-size: 1.25rem;
        margin-bottom: 1.5rem;
      }

      .city-btn {
        padding: 1.25rem;
        font-size: 1rem;
      }
    }
  `;

  @property({ type: Number })
  declare year: number | null;

  private cities = ['Málaga'];

  constructor() {
    super();
    this.year = null;
  }

  private selectCity(city: string) {
    // Normalizar ciudad para URL (remover acentos)
    const normalizedCity = city.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
    this.dispatchEvent(new CustomEvent('city-select', { detail: normalizedCity }));
  }

  render() {
    return html`
      <div class="city-container">
        <h2 class="title">Selecciona una ciudad</h2>
        <div class="cities-list">
          ${this.cities.map(
            city => html`
              <button class="city-btn" @click=${() => this.selectCity(city)}>
                <span class="icon">📍</span>${city}
              </button>
            `
          )}
        </div>
      </div>
    `;
  }
}

declare global {
  interface HTMLElementTagNameMap {
    'city-selector': CitySelector;
  }
}
