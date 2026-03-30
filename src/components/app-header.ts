import { LitElement, html, css } from 'lit';
import { customElement } from 'lit/decorators.js';

@customElement('app-header')
class AppHeader extends LitElement {
  static styles = css`
    :host {
      display: block;
      background: linear-gradient(135deg, #6a0572 0%, #4a0347 100%);
      padding: 1.5rem 1rem;
      color: white;
      box-shadow: 0 2px 8px rgba(0, 0, 0, 0.3);
    }

    .header-content {
      max-width: 768px;
      margin: 0 auto;
      text-align: center;
    }

    h1 {
      font-size: 2rem;
      font-weight: 700;
      margin: 0;
      letter-spacing: -0.5px;
    }

    .tagline {
      font-size: 0.875rem;
      opacity: 0.9;
      margin-top: 0.5rem;
    }

    @media (max-width: 480px) {
      :host {
        padding: 1rem;
      }

      h1 {
        font-size: 1.5rem;
      }
    }
  `;

  render() {
    return html`
      <div class="header-content">
        <h1>⛪ Cap-illita</h1>
        <p class="tagline">Itinerario de Semana Santa - Málaga</p>
      </div>
    `;
  }
}

declare global {
  interface HTMLElementTagNameMap {
    'app-header': AppHeader;
  }
}
