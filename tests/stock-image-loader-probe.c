/* Isolated probe for the unchanged official ImageLoader with global system PNG.
 * Run as a separate disposable process: no Core patch or installed plugin. */
#include <dlfcn.h>
#include <stdio.h>

int main(int argc, char **argv)
{
    if (argc != 3) return 2;
    if (!dlopen("libpng16.so.16", RTLD_NOW | RTLD_GLOBAL)) return 3;
    void *loader = dlopen(argv[1], RTLD_NOW | RTLD_LOCAL);
    if (!loader) { fprintf(stderr, "%s\n", dlerror()); return 4; }
    void *(*load)(FILE *, int, int) = dlsym(loader, "LoadPNG");
    FILE *file = fopen(argv[2], "rb");
    if (!file || !load) return 5;
    void *image = load(file, 12, 1024);
    fclose(file);
    puts(image ? "PASS: original stock PNG decoded" : "FAIL: decode returned null");
    /* The diagnostic process now exits; it never owns server image buffers. */
    return image ? 0 : 6;
}
