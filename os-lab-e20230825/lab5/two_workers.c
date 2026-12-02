#define _POSIX_C_SOURCE 200809L
#include <pthread.h>
#include <stdio.h>
#include <string.h>
#include <time.h>

struct job { int id; int steps; int result; };

static void *worker(void *arg) {
    struct job *job = arg;
    const struct timespec delay = {0, 20000000};
    for (int i = 0; i < job->steps; ++i) {
        job->result += job->id;
        nanosleep(&delay, NULL);
    }
    printf("worker %d finished\n", job->id);
    return NULL;
}

int main(void) {
    struct job a = { 2, 5, 0 };  // REPLACE 2 and 5 WITH YOUR ACTUAL id_a AND steps_a
    struct job b = { 9, 4, 0 };  // REPLACE 9 and 4 WITH YOUR ACTUAL id_b AND steps_b
    
    pthread_t t_a, t_b;
    int rc;

    rc = pthread_create(&t_a, NULL, worker, &a);
    if (rc) { fprintf(stderr, "create a: %s\n", strerror(rc)); return 1; }

    rc = pthread_create(&t_b, NULL, worker, &b);
    if (rc) { fprintf(stderr, "create b: %s\n", strerror(rc)); return 1; }

    rc = pthread_join(t_a, NULL);
    if (rc) { fprintf(stderr, "join a: %s\n", strerror(rc)); return 1; }

    rc = pthread_join(t_b, NULL);
    if (rc) { fprintf(stderr, "join b: %s\n", strerror(rc)); return 1; }

    printf("A result=%d B result=%d\n", a.result, b.result);
    printf("main finishing\n");
    return 0;
}
