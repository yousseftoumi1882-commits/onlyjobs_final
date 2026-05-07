# Service: FreelancerService

Generated from `frontend/src/app/services/freelancer.service.ts`.

## Source

- Path: `frontend/src/app/services/freelancer.service.ts`

## Angular Service

- `class`: `FreelancerService`
- (metadata not detected)

## Methods

- `constructor(private http: HttpClient)`
- `createRating(ratingData: RatingRequest): Observable<Rating>`
- `createReport(reportData: ReportRequest): Observable<Report>`
- `getFreelancer(id: number): Observable<Freelancer>`
- `getFreelancerAverageRating(freelancerId: number): Observable<AverageRating>`
- `getFreelancerDetail(id: number): Observable<FreelancerDetail>`
- `getFreelancerProfil(freelancerId: number): Observable<Profil>`
- `getFreelancerRatings(freelancerId: number): Observable<Rating[]>`
- `getFreelancerReports(freelancerId: number): Observable<Report[]>`
- `getFreelancers(): Observable<FreelancerDetail[]>`
- `getReports(): Observable<Report[]>`
- `getStats(): Observable<Stats>`
- `notifyRatingChanged(freelancerId: number): void`
