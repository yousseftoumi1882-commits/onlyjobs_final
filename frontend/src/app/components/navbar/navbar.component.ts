import { Component, output } from '@angular/core';
import { AuthService } from '../../services/auth.service';
import { ToastService } from '../../services/toast.service';
import { environment } from '../../../environments/environment';

@Component({
  selector: 'app-navbar',
  standalone: true,
  templateUrl: './navbar.component.html',
  styleUrl: './navbar.component.css'
})
export class NavbarComponent {
  activeSection = 'freelancers';

  sectionChanged = output<string>();
  openLogin = output<void>();
  openRegister = output<void>();

  constructor(
    public authService: AuthService,
    private toastService: ToastService
  ) {}

  changeSection(section: string): void {
    this.activeSection = section;
    this.sectionChanged.emit(section);
  }

  logout(): void {
    this.authService.logout();
    this.toastService.info('Vous etes deconnecte');
  }

  openStripeCheckout(): void {
    const url = environment.stripeCheckoutUrl;
    if (!url || url.includes('replace_me')) {
      this.toastService.error('Lien Stripe manquant. Configurez stripeCheckoutUrl.');
      return;
    }
    window.open(url, '_blank');
  }
}
