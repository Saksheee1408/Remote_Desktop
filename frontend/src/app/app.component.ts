import { Component } from '@angular/core';
import { ConnectionFormComponent } from './components/connection-form/connection-form.component';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [ConnectionFormComponent],
  templateUrl: './app.component.html',
  styleUrl: './app.component.css'
})
export class AppComponent {
  title = 'frontend';
}
