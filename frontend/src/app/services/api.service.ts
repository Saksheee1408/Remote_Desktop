import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({
    providedIn: 'root'
})
export class ApiService {
    private apiUrl = '/api'; // We will configure proxy to forward this to backend

    constructor(private http: HttpClient) { }

    createConnection(data: any): Observable<any> {
        return this.http.post(`${this.apiUrl}/create-connection`, data);
    }
}
