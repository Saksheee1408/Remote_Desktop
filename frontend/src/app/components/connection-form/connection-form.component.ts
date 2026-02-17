import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ApiService } from '../../services/api.service';

@Component({
    selector: 'app-connection-form',
    standalone: true,
    imports: [CommonModule, FormsModule],
    templateUrl: './connection-form.component.html',
    styleUrls: ['./connection-form.component.css']
})
export class ConnectionFormComponent {
    formData = {
        ip: '',
        username: '',
        password: '',
        domain: ''
    };
    isLoading = false;
    errorMessage = '';

    constructor(private apiService: ApiService) { }

    onSubmit() {
        this.isLoading = true;
        this.errorMessage = '';

        this.apiService.createConnection(this.formData).subscribe({
            next: (response) => {
                if (response.redirect_url) {
                    window.location.href = response.redirect_url;
                } else {
                    this.isLoading = false;
                    this.errorMessage = 'No redirect URL returned';
                }
            },
            error: (error) => {
                console.error('Error creating connection:', error);
                this.isLoading = false;
                this.errorMessage = error.error?.detail || 'Failed to create connection';
            }
        });
    }
}
