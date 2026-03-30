import { LitElement, html, css } from 'lit';
import { customElement } from 'lit/decorators.js';

@customElement('year-selector')
class YearSelector extends LitElement {
  static styles = css`
    :host {
      display: block;
      padding: 2rem 1rem;
    }

    .year-container {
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

    .years-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(120px, 1fr));
      gap: 1rem;
    }

    .year-btn {
      padding: 1.5rem;
      background: white;
      border: 3px solid #6a0572;
      border-radius: 12px;
      font-size: 1.25rem;
      font-weight: 600;
      cursor: pointer;
      color: #6a0572;
      transition: all 0.3s ease;
      box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }

    .year-btn:hover,
    .year-btn:active {
      background: #6a0572;
      color: white;
      transform: translateY(-2px);
      box-shadow: 0 6px 12px rgba(106, 5, 114, 0.3);
    }

    @media (max-width: 480px) {
      :host {
        padding: 1.5rem 1rem;
      }

      .title {
        font-size: 1.25rem;
        margin-bottom: 1.5rem;
      }

      .years-grid {
        grid-template-columns: repeat(2, 1fr);
      }
    }
  `;

  private years = [2024, 2025, 2026, 2027];

  private selectYear(year: number) {
    this.dispatchEvent(new CustomEvent('year-select', { detail: year }));
  }

  render() {
    return html`
      <div class="year-container">
        <h2 class="title">Selecciona un año</h2>
        <div class="years-grid">
          ${this.years.map(
            year => html`
              <button class="year-btn" @click=${() => this.selectYear(year)}>
                ${year}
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
    'year-selector': YearSelector;
  }
}
