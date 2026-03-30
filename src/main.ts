import { LitElement, html, css } from 'lit';
import { customElement, state } from 'lit/decorators.js';
import './components/app-header';
import './components/year-selector';
import './components/city-selector';
import './components/day-viewer';
import './components/day-navigation';

@customElement('app-root')
class AppRoot extends LitElement {
  static styles = css`
    :host {
      display: flex;
      flex-direction: column;
      min-height: 100vh;
      background: linear-gradient(135deg, #6a0572 0%, #1a0033 100%);
      color: #333;
    }

    .container {
      flex: 1;
      display: flex;
      flex-direction: column;
      overflow: hidden;
    }

    .nav-top {
      padding: 0;
      background: white;
      border-bottom: 2px solid #6a0572;
      flex-shrink: 0;
    }

    .content {
      flex: 1;
      overflow-y: auto;
      -webkit-overflow-scrolling: touch;
    }

    @media (max-width: 768px) {
      :host {
        min-height: 100vh;
      }
    }
  `;

  @state() declare currentPage: 'year' | 'city' | 'day';
  @state() declare selectedYear: number | null;
  @state() declare selectedCity: string | null;
  @state() declare currentDay: number;

  constructor() {
    super();
    this.currentPage = 'year';
    this.selectedYear = null;
    this.selectedCity = null;
    this.currentDay = 1;
  }

  private handleYearSelect(year: number) {
    this.selectedYear = year;
    this.currentPage = 'city';
  }

  private handleCitySelect(city: string) {
    this.selectedCity = city;
    this.currentPage = 'day';
    this.currentDay = 1;
  }

  private handleDayChange(day: number) {
    this.currentDay = day;
  }

  private handleBack() {
    if (this.currentPage === 'city') {
      this.currentPage = 'year';
      this.selectedYear = null;
    } else if (this.currentPage === 'day') {
      this.currentPage = 'city';
      this.selectedCity = null;
    }
  }

  connectedCallback() {
    super.connectedCallback();
    
    // Vite PWA maneja automáticamente el registro del Service Worker
    // No necesitan hacer nada aquí, Vite se encarga
  }

  render() {
    return html`
      <app-header></app-header>
      
      <div class="container">
        ${this.currentPage === 'day'
          ? html`<div class="nav-top">
              <day-navigation 
                .currentDay=${this.currentDay}
                .year=${this.selectedYear}
                .city=${this.selectedCity}
                @prev=${() => this.handleBack()}
                @next=${(e: CustomEvent) => this.handleDayChange(e.detail)}
              ></day-navigation>
            </div>`
          : ''
        }
        
        <div class="content">
          ${this.currentPage === 'year'
            ? html`<year-selector @year-select=${(e: CustomEvent) => this.handleYearSelect(e.detail)}></year-selector>`
            : this.currentPage === 'city'
            ? html`<city-selector 
                .year=${this.selectedYear}
                @city-select=${(e: CustomEvent) => this.handleCitySelect(e.detail)}
              ></city-selector>`
            : html`<day-viewer 
                .year=${this.selectedYear}
                .city=${this.selectedCity}
                .day=${this.currentDay}
              ></day-viewer>`
          }
        </div>
      </div>
    `;
  }
}

declare global {
  interface HTMLElementTagNameMap {
    'app-root': AppRoot;
  }
}

const app = document.getElementById('app');
if (app) {
  app.appendChild(document.createElement('app-root'));
}
