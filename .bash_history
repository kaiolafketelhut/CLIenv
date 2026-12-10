    foreach (y; 0..h) {
        foreach (x; 0..w) {
            ubyte v = 0;
            // body: ellipse
            double b = ((x-56.0)*(x-56.0))/(24.0*24.0) + ((y-38.0)*(y-38.0))/(10.0*10.0);
            if (b < 1) v = 255;
            // head: wide circle right
            if (sqrt(cast(double)((x-84)*(x-84) + (y-36)*(y-36))) < 11) v = 255;
            // big eyes: 2 black dots with white ring
            if (sqrt(cast(double)((x-82)*(x-82) + (y-32)*(y-32))) < 3) v = 255;
            if (sqrt(cast(double)((x-82)*(x-82) + (y-32)*(y-32))) < 1.5) v = 0;
            if (sqrt(cast(double)((x-90)*(x-90) + (y-32)*(y-32))) < 3) v = 255;
            if (sqrt(cast(double)((x-90)*(x-90) + (y-32)*(y-32))) < 1.5) v = 0;
            // legs: 4 bars with toe pads - wider feet
            if (x >= 40 && x <= 48 && y >= 44 && y <= 54) v = 255;
            if (x >= 54 && x <= 62 && y >= 44 && y <= 54) v = 255;
            if (x >= 64 && x <= 72 && y >= 44 && y <= 54) v = 255;
            // tail: fat curvy bar left
            double ty = 38 + 5 * sin((x - 12) * 0.15);
            if (x >= 12 && x <= 34 && abs(y - ty) < 4) v = 255;
            // spots: black dots
            if (sqrt(cast(double)((x-48)*(x-48) + (y-36)*(y-36))) < 2) v = 0;
            if (sqrt(cast(double)((x-62)*(x-62) + (y-40)*(y-40))) < 2) v = 0;
            raw ~= v;
        }
    }
    ubyte[] header = cast(ubyte[])"XIMG" ~ [cast(ubyte)1, cast(ubyte)1];
    header ~= nativeToLittleEndian(cast(int)w);
    header ~= nativeToLittleEndian(cast(int)h);
    auto comp = compress(raw);
    std.file.write("rm58.ximg", header ~ comp);
    std.file.write("rm58.raw", raw);
    writefln("made rm58.ximg %s bytes, raw %s bytes", header.length + comp.length, raw.length);
}
EOF

cp make58.d MAIN.P
/usr/bin/ldc2 make58.d -of=make58_tool
./make58_tool
ls -lh rm58.* MAIN.P
cp MAIN.P main.e
cp MAIN.P main.vala
cp MAIN.P main.vapi
ls -lh main.e main.vala main.vapi
git add rm58.ximg rm58.raw make58.d MAIN.P main.e main.vala main.vapi
git commit -m "Add rm58.ximg gecko in D + MAIN.P + main.e + main.vala + main.vapi"
git push
cat > make59.d << 'EOF'
import std.stdio;
import std.file;
import std.zlib;
import std.bitmanip;
import std.math;

void main() {
    int w = 120, h = 64;
    ubyte[] raw;
    foreach (y; 0..h) {
        foreach (x; 0..w) {
            ubyte v = 0;
            // body: ellipse
            double b = ((x-56.0)*(x-56.0))/(25.0*25.0) + ((y-38.0)*(y-38.0))/(11.0*11.0);
            if (b < 1) v = 255;
            // head: circle right
            if (sqrt(cast(double)((x-84)*(x-84) + (y-34)*(y-34))) < 10) v = 255;
            // dewlap: triangle under head
            if (x >= 80 && x <= 88 && y >= 42 && y <= 42 + (88 - x)) v = 255;
            // dorsal spikes: small triangles on back
            if (x >= 42 && x <= 46 && y >= 24 && y <= 24 + (x - 42)) v = 255;
            if (x >= 54 && x <= 58 && y >= 24 && y <= 24 + (x - 54)) v = 255;
            if (x >= 66 && x <= 70 && y >= 26 && y <= 26 + (x - 66)) v = 255;
            // eye: black dot
            if (sqrt(cast(double)((x-84)*(x-84) + (y-30)*(y-30))) < 2) v = 0;
            // legs: 4 bars
            if (x >= 40 && x <= 46 && y >= 46 && y <= 56) v = 255;
            if (x >= 54 && x <= 60 && y >= 46 && y <= 56) v = 255;
            if (x >= 66 && x <= 72 && y >= 46 && y <= 56) v = 255;
            // tail: long bar left + taper
            if (x >= 14 && x <= 32 && y >= 36 && y <= 40) v = 255;
            // stripes on tail: black dots
            if (sqrt(cast(double)((x-20)*(x-20) + (y-38)*(y-38))) < 1.5) v = 0;
            if (sqrt(cast(double)((x-28)*(x-28) + (y-38)*(y-38))) < 1.5) v = 0;
            raw ~= v;
        }
    }
    ubyte[] header = cast(ubyte[])"XIMG" ~ [cast(ubyte)1, cast(ubyte)1];
    header ~= nativeToLittleEndian(cast(int)w);
    header ~= nativeToLittleEndian(cast(int)h);
    auto comp = compress(raw);
    std.file.write("rm59.ximg", header ~ comp);
    std.file.write("rm59.raw", raw);
    writefln("made rm59.ximg %s bytes, raw %s bytes", header.length + comp.length, raw.length);
}
EOF

cp make59.d MAIN.P
/usr/bin/ldc2 make59.d -of=make59_tool
./make59_tool
ls -lh rm59.* MAIN.P
cp MAIN.P main.e
cp MAIN.P main.vala
cp MAIN.P main.vapi
ls -lh main.e main.vala main.vapi
git add rm59.ximg rm59.raw make59.d MAIN.P main.e main.vala main.vapi
git commit -m "Add rm59.ximg iguana in D + MAIN.P + main.e + main.vala + main.vapi"
git push
cat > make60.d << 'EOF'
import std.stdio;
import std.file;
import std.zlib;
import std.bitmanip;
import std.math;

void main() {
    int w = 120, h = 64;
    ubyte[] raw;
    foreach (y; 0..h) {
        foreach (x; 0..w) {
            ubyte v = 0;
            // body: big ellipse
            double b = ((x-56.0)*(x-56.0))/(28.0*28.0) + ((y-38.0)*(y-38.0))/(12.0*12.0);
            if (b < 1) v = 255;
            // head: big circle right
            if (sqrt(cast(double)((x-86)*(x-86) + (y-34)*(y-34))) < 12) v = 255;
            // snout: bar right
            if (x >= 92 && x <= 104 && y >= 34 && y <= 42) v = 255;
            // forked tongue: 2 bars
            if (x >= 104 && x <= 110 && y >= 36 && y <= 38) v = 255;
            if (x >= 104 && x <= 110 && y >= 40 && y <= 42) v = 255;
            // eye: black dot
            if (sqrt(cast(double)((x-84)*(x-84) + (y-30)*(y-30))) < 2) v = 0;
            // legs: 4 thick bars
            if (x >= 38 && x <= 46 && y >= 46 && y <= 58) v = 255;
            if (x >= 54 && x <= 62 && y >= 46 && y <= 58) v = 255;
            if (x >= 68 && x <= 76 && y >= 46 && y <= 58) v = 255;
            // tail: long thick bar left
            if (x >= 12 && x <= 30 && y >= 36 && y <= 42) v = 255;
            // back scales: black dots
            if (sqrt(cast(double)((x-48)*(x-48) + (y-34)*(y-34))) < 2) v = 0;
            if (sqrt(cast(double)((x-62)*(x-62) + (y-40)*(y-40))) < 2) v = 0;
            if (sqrt(cast(double)((x-70)*(x-70) + (y-32)*(y-32))) < 2) v = 0;
            raw ~= v;
        }
    }
    ubyte[] header = cast(ubyte[])"XIMG" ~ [cast(ubyte)1, cast(ubyte)1];
    header ~= nativeToLittleEndian(cast(int)w);
    header ~= nativeToLittleEndian(cast(int)h);
    auto comp = compress(raw);
    std.file.write("rm60.ximg", header ~ comp);
    std.file.write("rm60.raw", raw);
    writefln("made rm60.ximg %s bytes, raw %s bytes", header.length + comp.length, raw.length);
}
EOF

cp make60.d MAIN.P
/usr/bin/ldc2 make60.d -of=make60_tool
./make60_tool
ls -lh rm60.* MAIN.P
cp MAIN.P main.e
cp MAIN.P main.vala
cp MAIN.P main.vapi
ls -lh main.e main.vala main.vapi
git add rm60.ximg rm60.raw make60.d MAIN.P main.e main.vala main.vapi
git commit -m "Add rm60.ximg komodo dragon in D + MAIN.P + main.e + main.vala + main.vapi"
git push
cat > make61.d << 'EOF'
import std.stdio;
import std.file;
import std.zlib;
import std.bitmanip;
import std.math;

void main() {
    int w = 120, h = 64;
    ubyte[] raw;
    foreach (y; 0..h) {
        foreach (x; 0..w) {
            ubyte v = 0;
            // body: ellipse
            double b = ((x-56.0)*(x-56.0))/(24.0*24.0) + ((y-38.0)*(y-38.0))/(10.0*10.0);
            if (b < 1) v = 255;
            // head: wide circle right
            if (sqrt(cast(double)((x-82)*(x-82) + (y-36)*(y-36))) < 12) v = 255;
            // gills: 3 small bars each side - feathery
            if (x >= 68 && x <= 74 && y >= 22 && y <= 26) v = 255;
            if (x >= 68 && x <= 74 && y >= 28 && y <= 32) v = 255;
            if (x >= 68 && x <= 74 && y >= 34 && y <= 38) v = 255;
            if (x >= 88 && x <= 94 && y >= 22 && y <= 26) v = 255;
            if (x >= 88 && x <= 94 && y >= 28 && y <= 32) v = 255;
            // eyes: 2 black dots
            if (sqrt(cast(double)((x-78)*(x-78) + (y-30)*(y-30))) < 2) v = 0;
            if (sqrt(cast(double)((x-88)*(x-88) + (y-30)*(y-30))) < 2) v = 0;
            // smile: small bar
            if (x >= 80 && x <= 88 && y >= 40 && y <= 42) v = 0;
            // legs: 4 small bars
            if (x >= 40 && x <= 45 && y >= 46 && y <= 54) v = 255;
            if (x >= 54 && x <= 59 && y >= 46 && y <= 54) v = 255;
            if (x >= 66 && x <= 71 && y >= 46 && y <= 54) v = 255;
            // tail: fin - triangle left
            if (x >= 14 && x <= 32 && y >= 34 && y <= 34 + (32 - x)) v = 255;
            if (x >= 14 && x <= 32 && y >= 38 - (32 - x) && y <= 38) v = 255;
            raw ~= v;
        }
    }
    ubyte[] header = cast(ubyte[])"XIMG" ~ [cast(ubyte)1, cast(ubyte)1];
    header ~= nativeToLittleEndian(cast(int)w);
    header ~= nativeToLittleEndian(cast(int)h);
    auto comp = compress(raw);
    std.file.write("rm61.ximg", header ~ comp);
    std.file.write("rm61.raw", raw);
    writefln("made rm61.ximg %s bytes, raw %s bytes", header.length + comp.length, raw.length);
}
EOF

cp make61.d MAIN.P
/usr/bin/ldc2 make61.d -of=make61_tool
./make61_tool
ls -lh rm61.* MAIN.P
cp MAIN.P main.e
cp MAIN.P main.vala
cp MAIN.P main.vapi
ls -lh main.e main.vala main.vapi
git add rm61.ximg rm61.raw make61.d MAIN.P main.e main.vala main.vapi
git commit -m "Add rm61.ximg axolotl in D + MAIN.P + main.e + main.vala + main.vapi"
git push
cat > make62.d << 'EOF'
import std.stdio;
import std.file;
import std.zlib;
import std.bitmanip;
import std.math;

void main() {
    int w = 120, h = 64;
    ubyte[] raw;
    foreach (y; 0..h) {
        foreach (x; 0..w) {
            ubyte v = 0;
            // body: ellipse
            double b = ((x-56.0)*(x-56.0))/(26.0*26.0) + ((y-38.0)*(y-38.0))/(10.0*10.0);
            if (b < 1) v = 255;
            // head: circle right
            if (sqrt(cast(double)((x-84)*(x-84) + (y-36)*(y-36))) < 11) v = 255;
            // eyes: 2 black dots
            if (sqrt(cast(double)((x-80)*(x-80) + (y-32)*(y-32))) < 2) v = 0;
            if (sqrt(cast(double)((x-90)*(x-90) + (y-32)*(y-32))) < 2) v = 0;
            // legs: 4 bars
            if (x >= 40 && x <= 46 && y >= 44 && y <= 54) v = 255;
            if (x >= 54 && x <= 60 && y >= 44 && y <= 54) v = 255;
            if (x >= 66 && x <= 72 && y >= 44 && y <= 54) v = 255;
            // tail: long bar left + tip
            if (x >= 12 && x <= 32 && y >= 36 && y <= 40) v = 255;
            if (sqrt(cast(double)((x-12)*(x-12) + (y-38)*(y-38))) < 3) v = 255;
            // yellow spots: black dots - salamander pattern
            if (sqrt(cast(double)((x-46)*(x-46) + (y-34)*(y-34))) < 2) v = 0;
            if (sqrt(cast(double)((x-58)*(x-58) + (y-40)*(y-40))) < 2) v = 0;
            if (sqrt(cast(double)((x-68)*(x-68) + (y-34)*(y-34))) < 2) v = 0;
            if (sqrt(cast(double)((x-76)*(x-76) + (y-40)*(y-40))) < 2) v = 0;
            raw ~= v;
        }
    }
    ubyte[] header = cast(ubyte[])"XIMG" ~ [cast(ubyte)1, cast(ubyte)1];
    header ~= nativeToLittleEndian(cast(int)w);
    header ~= nativeToLittleEndian(cast(int)h);
    auto comp = compress(raw);
    std.file.write("rm62.ximg", header ~ comp);
    std.file.write("rm62.raw", raw);
    writefln("made rm62.ximg %s bytes, raw %s bytes", header.length + comp.length, raw.length);
}
EOF

cp make62.d MAIN.P
/usr/bin/ldc2 make62.d -of=make62_tool
./make62_tool
ls -lh rm62.* MAIN.P
cp MAIN.P main.e
cp MAIN.P main.vala
cp MAIN.P main.vapi
cp MAIN.P Main.W
ls -lh MAIN.P main.e main.vala main.vapi Main.W
git add rm62.ximg rm62.raw make62.d MAIN.P main.e main.vala main.vapi Main.W
git commit -m "Add rm62.ximg salamander in D + MAIN.P + main.e + main.vala + main.vapi + Main.W"
git push
cat > make63.d << 'EOF'
import std.stdio;
import std.file;
import std.zlib;
import std.bitmanip;
import std.math;

void main() {
    int w = 120, h = 64;
    ubyte[] raw;
    foreach (y; 0..h) {
        foreach (x; 0..w) {
            ubyte v = 0;
            // body: ellipse
            double b = ((x-56.0)*(x-56.0))/(24.0*24.0) + ((y-38.0)*(y-38.0))/(9.0*9.0);
            if (b < 1) v = 255;
            // head: small circle right
            if (sqrt(cast(double)((x-82)*(x-82) + (y-36)*(y-36))) < 9) v = 255;
            // crest: small bar on back top
            if (x >= 44 && x <= 68 && y >= 26 && y <= 28) v = 255;
            // eyes: 2 black dots
            if (sqrt(cast(double)((x-79)*(x-79) + (y-33)*(y-33))) < 1.5) v = 0;
            if (sqrt(cast(double)((x-87)*(x-87) + (y-33)*(y-33))) < 1.5) v = 0;
            // legs: 4 small bars
            if (x >= 42 && x <= 46 && y >= 44 && y <= 52) v = 255;
            if (x >= 54 && x <= 58 && y >= 44 && y <= 52) v = 255;
            if (x >= 66 && x <= 70 && y >= 44 && y <= 52) v = 255;
            // tail: wavy bar left
            double ty = 38 + 4 * sin((x - 14) * 0.2);
            if (x >= 14 && x <= 34 && abs(y - ty) < 3) v = 255;
            // belly spots: black dots
            if (sqrt(cast(double)((x-50)*(x-50) + (y-38)*(y-38))) < 1.5) v = 0;
            if (sqrt(cast(double)((x-62)*(x-62) + (y-38)*(y-38))) < 1.5) v = 0;
            raw ~= v;
        }
    }
    ubyte[] header = cast(ubyte[])"XIMG" ~ [cast(ubyte)1, cast(ubyte)1];
    header ~= nativeToLittleEndian(cast(int)w);
    header ~= nativeToLittleEndian(cast(int)h);
    auto comp = compress(raw);
    std.file.write("rm63.ximg", header ~ comp);
    std.file.write("rm63.raw", raw);
    writefln("made rm63.ximg %s bytes, raw %s bytes", header.length + comp.length, raw.length);
}
EOF

cp make63.d MAIN.P
/usr/bin/ldc2 make63.d -of=make63_tool
./make63_tool
ls -lh rm63.* MAIN.P
cp MAIN.P main.e
cp MAIN.P main.vala
cp MAIN.P main.vapi
cp MAIN.P Main.W
ls -lh MAIN.P main.e main.vala main.vapi Main.W
git add rm63.ximg rm63.raw make63.d MAIN.P main.e main.vala main.vapi Main.W
git commit -m "Add rm63.ximg newt in D + MAIN.P + main.e + main.vala + main.vapi + Main.W"
git push
cat ~/index.html/Main.W && termux-clipboard-set < ~/index.html/Main.W
cat << 'EOF' > ~/index.html/Main.W
import std.stdio;
import std.file;
import std.zlib;
import std.bitmanip;
import std.math;
import std.net.curl;

void main() {
    writeln("Connecting to GSA Open API...");
    try {
        auto client = HTTP("https://api.gsa.gov/travel/perdiem/v2/rates/conus/lodging/2026");
        client.addRequestHeader("x-api-key", "DEMO_KEY");
        client.addRequestHeader("Accept", "application/json");
        
        ubyte[] responseData;
        client.onReceive = (ubyte[] data) {
            responseData ~= data;
            return data.length;
        };
        client.perform();
        
        writeln("API Connection successful! Fetched ", responseData.length, " bytes.");
    } catch (Exception e) {
        writeln("API Connection Notice: ", e.msg);
    }

    int w = 120, h = 64;
    ubyte[] raw;
    foreach (y; 0..h) {
        foreach (x; 0..w) {
            ubyte v = 0;
            // body: ellipse
            double b = ((x-56.0)*(x-56.0))/(24.0*24.0) + ((y-38.0)*(y-38.0))/(9.0*9.0);
            if (b < 1) v = 255;
            // head: small circle right
            if (sqrt(cast(double)((x-82)*(x-82) + (y-36)*(y-36))) < 9) v = 255;
            // crest: small bar on back top
            if (x >= 44 && x <= 68 && y >= 26 && y <= 28) v = 255;
            // eyes: 2 black dots
            if (sqrt(cast(double)((x-79)*(x-79) + (y-33)*(


cat << 'EOF' > ~/index.html/Main.W
import std.stdio;
import std.file;
import std.zlib;
import std.bitmanip;
import std.math;
import std.net.curl;

void main() {
    writeln("Connecting to GSA Open API...");
    try {
        auto client = HTTP("https://api.gsa.gov/travel/perdiem/v2/rates/conus/lodging/2026");
        client.addRequestHeader("x-api-key", "DEMO_KEY");
        client.addRequestHeader("Accept", "application/json");
        
        ubyte[] responseData;
        client.onReceive = (ubyte[] data) {
            responseData ~= data;
            return data.length;
        };
        client.perform();
        
        writeln("API Connection successful! Fetched ", responseData.length, " bytes.");
    } catch (Exception e) {
        writeln("API Connection Notice: ", e.msg);
    }

    int w = 120, h = 64;
    ubyte[] raw;
    foreach (y; 0..h) {
        foreach (x; 0..w) {
            ubyte v = 0;
            // body: ellipse
            double b = ((x-56.0)*(x-56.0))/(24.0*24.0) + ((y-38.0)*(y-38.0))/(9.0*9.0);
            if (b < 1) v = 255;
            // head: small circle right
            if (sqrt(cast(double)((x-82)*(x-82) + (y-36)*(y-36))) < 9) v = 255;
            // crest: small bar on back top
            if (x >= 44 && x <= 68 && y >= 26 && y <= 28) v = 255;
            // eyes: 2 black dots
            if (sqrt(cast(double)((x-79)*(x-79) + (y-33)*(y-33))) < 1.5) v = 0;
            if (sqrt(cast(double)((x-87)*(x-87) + (y-33)*(y-33))) < 1.5) v = 0;
            // legs: 4 small bars
            if (x >= 42 && x <= 46 && y >= 44 && y <= 52) v = 255;
            if (x >= 54 && x <= 58 && y >= 44 && y <= 52) v = 255;
            if (x >= 66 && x <= 70 && y >= 44 && y <= 52) v = 255;
            // tail: wavy bar left
            double ty = 38 + 4 * sin((x - 14) * 0.2);
            if (x >= 14 && x <= 34 && abs(y - ty) < 3) v = 255;
            // belly spots: black dots
            if (sqrt(cast(double)((x-50)*(x-50) + (y-38)*(y-38))) < 1.5) v = 0;
            if (sqrt(cast(double)((x-62)*(x-62) + (y-38)*(y-38))) < 1.5) v = 0;
            raw ~= v;
        }
    }
    ubyte[] header = cast(ubyte[])"XIMG" ~ [cast(ubyte)1, cast(ubyte)1];
    header ~= nativeToLittleEndian(cast(int)w);
    header ~= nativeToLittleEndian(cast(int)h);
    auto comp = compress(raw);
    std.file.write("rm63.ximg", header ~ comp);
    std.file.write("rm63.raw", raw);
    writefln("made rm63.ximg %s bytes, raw %s bytes", header.length + comp.length, raw.length);
}
EOF

dmd Main.W  # or your preferred D compiler/tool (e.g., rdmd Main.W)
git add Main.W
git commit -m "Integrate GSA API client into Main.W"
git push
rdmd Main.W
/root/ldc2-1.36.0-linux-aarch64/bin/ldc2 Main.W
./Main
/root/ldc2-1.36.0-linux-aarch64/bin/ldc2 -x=d Main.W
cp Main.W Main.d
rdmd Main.d
git add Main.d rm63.ximg rm63.raw
git commit -m "Successfully integrated GSA API per-diem data feed and generated rm63.ximg"
git push
cat << 'EOF' > ~/index.html/Main.d
import std.stdio;
import std.file;
import std.zlib;
import std.bitmanip;
import std.math;
import std.net.curl;

void main() {
    string[string] endpoints = [
        "PerDiem"     : "https://api.gsa.gov/travel/perdiem/v2/rates/conus/lodging/2026",
        "DataGov_v4"  : "https://api.gsa.gov/technology/datagov/v4/search?q=climate",
        "DataGov_Harv": "https://api.gsa.gov/technology/datagov_harvest/v2/harvest_sources/",
        "Regulations" : "https://api.regulations.gov/v4/dockets?filter[searchTerm]=water",
        "CALC_Rates"  : "https://api.gsa.gov/acquisition/calc/v3/api/ceilingrates/?q=engineer",
        "Analytics"   : "https://api.gsa.gov/analytics/dap/v2/reports/site/data"
    ];

    size_t totalBytes = 0;
    foreach (name, url; endpoints) {
        try {
            auto client = HTTP(url);
            client.addRequestHeader("x-api-key", "DEMO_KEY");
            client.addRequestHeader("Accept", "application/json");
            
            ubyte[] responseData;
            client.onReceive = (ubyte[] data) {
                responseData ~= data;
                return data.length;
            };
            client.perform();
            totalBytes += responseData.length;
            writefln("[OK] %-12s -> %s bytes", name, responseData.length);
        } catch (Exception e) {
            writefln("[ERR] %-11s -> %s", name, e.msg);
        }
    }
    writefln("Total GSA payload fetched: %s bytes", totalBytes);

    int w = 120, h = 64;
    ubyte[] raw;
    foreach (y; 0..h) {
        foreach (x; 0..w) {
            ubyte v = 0;
            double b = ((x-56.0)*(x-56.0))/(24.0*24.0) + ((y-38.0)*(y-38.0))/(9.0*9.0);
            if (b < 1) v = 255;
            if (sqrt(cast(double)((x-82)*(x-82) + (y-36)*(y-36))) < 9) v = 255;
            if (x >= 44 && x <= 68 && y >= 26 && y <= 28) v = 255;
            if (sqrt(cast(double)((x-79)*(x-79) + (y-33)*(y-33))) < 1.5) v = 0;
            if (sqrt(cast(double)((x-87)*(x-87) + (y-33)*(y-33))) < 1.5) v = 0;
            if (x >= 42 && x <= 46 && y >= 44 && y <= 52) v = 255;
            if (x >= 54 && x <= 58 && y >= 44 && y <= 52) v = 255;
            if (x >= 66 && x <= 70 && y >= 44 && y <= 52) v = 255;
            double ty = 38 + 4 * sin((x - 14) * 0.2);
            if (x >= 14 && x <= 34 && abs(y - ty) < 3) v = 255;
            if (sqrt(cast(double)((x-50)*(x-50) + (y-38)*(y-38))) < 1.5) v = 0;
            if (sqrt(cast(double)((x-62)*(x-62) + (y-38)*(y-38))) < 1.5) v = 0;
            raw ~= v;
        }
    }
    ubyte[] header = cast(ubyte[])"XIMG" ~ [cast(ubyte)1, cast(ubyte)1];
    header ~= nativeToLittleEndian(cast(int)w);
    header ~= nativeToLittleEndian(cast(int)h);
    auto comp = compress(raw);
    std.file.write("rm63.ximg", header ~ comp);
    std.file.write("rm63.raw", raw);
    writefln("made rm63.ximg %s bytes, raw %s bytes", header.length + comp.length, raw.length);
}
EOF

cp ~/index.html/Main.d ~/index.html/Main.W
rdmd ~/index.html/Main.d
cat << 'EOF' > ~/index.html/Main.d
import std.stdio;
import std.file;
import std.zlib;
import std.bitmanip;
import std.math;
import std.net.curl;

void main() {
    // Endpoints including SAM.gov Entity Management API
    string[string] endpoints = [
        "PerDiem"     : "https://api.gsa.gov/travel/perdiem/v2/rates/conus/lodging/2026",
        "DataGov_v4"  : "https://api.gsa.gov/technology/datagov/v4/search?q=climate",
        "CALC_Rates"  : "https://api.gsa.gov/acquisition/calc/v3/api/ceilingrates/?q=engineer",
        "Analytics"   : "https://api.gsa.gov/analytics/dap/v2/reports/site/data",
        "SAM_Entity"  : "https://api.sam.gov/entity-information/v3/entities?ueiSAM=VQE1VLLCX2N4"
    ];

    size_t totalBytes = 0;
    foreach (name, url; endpoints) {
        try {
            auto client = HTTP(url);
            // Use your SAM.gov API key for SAM_Entity, or DEMO_KEY for public api.data.gov endpoints
            if (name == "SAM_Entity") {
                client.addRequestHeader("x-api-key", "YOUR_SAM_GOV_API_KEY"); // Replace with your key from SAM.gov workspace
            } else {
                client.addRequestHeader("x-api-key", "DEMO_KEY");
            }
            client.addRequestHeader("Accept", "application/json");
            
            ubyte[] responseData;
            client.onReceive = (ubyte[] data) {
                responseData ~= data;
                return data.length;
            };
            client.perform();
            totalBytes += responseData.length;
            writefln("[OK] %-12s -> %s bytes", name, responseData.length);
        } catch (Exception e) {
            writefln("[ERR] %-11s -> %s", name, e.msg);
        }
    }
    writefln("Total payload fetched: %s bytes", totalBytes);

    int w = 120, h = 64;
    ubyte[] raw;
    foreach (y; 0..h) {
        foreach (x; 0..w) {
            ubyte v = 0;
            double b = ((x-56.0)*(x-56.0))/(24.0*24.0) + ((y-38.0)*(y-38.0))/(9.0*9.0);
            if (b < 1) v = 255;
            if (sqrt(cast(double)((x-82)*(x-82) + (y-36)*(y-36))) < 9) v = 255;
            if (x >= 44 && x <= 68 && y >= 26 && y <= 28) v = 255;
            if (sqrt(cast(double)((x-79)*(x-79) + (y-33)*(y-33))) < 1.5) v = 0;
            if (sqrt(cast(double)((x-87)*(x-87) + (y-33)*(y-33))) < 1.5) v = 0;
            if (x >= 42 && x <= 46 && y >= 44 && y <= 52) v = 255;
            if (x >= 54 && x <= 58 && y >= 44 && y <= 52) v = 255;
            if (x >= 66 && x <= 70 && y >= 44 && y <= 52) v = 255;
            double ty = 38 + 4 * sin((x - 14) * 0.2);
            if (x >= 14 && x <= 34 && abs(y - ty) < 3) v = 255;
            if (sqrt(cast(double)((x-50)*(x-50) + (y-38)*(y-38))) < 1.5) v = 0;
            if (sqrt(cast(double)((x-62)*(x-62) + (y-38)*(y-38))) < 1.5) v = 0;
            raw ~= v;
        }
    }
    ubyte[] header = cast(ubyte[])"XIMG" ~ [cast(ubyte)1, cast(ubyte)1];
    header ~= nativeToLittleEndian(cast(int)w);
    header ~= nativeToLittleEndian(cast(int)h);
    auto comp = compress(raw);
    std.file.write("rm63.ximg", header ~ comp);
    std.file.write("rm63.raw", raw);
    writefln("made rm63.ximg %s bytes, raw %s bytes", header.length + comp.length, raw.length);
}
EOF

cp ~/index.html/Main.d ~/index.html/Main.W
rdmd ~/index.html/Main.d
cat << 'EOF' > ~/index.html/Main.d
import std.stdio;
import std.file;
import std.zlib;
import std.bitmanip;
import std.math;
import std.net.curl;

void main() {
    string[string] endpoints = [
        "PerDiem"     : "https://api.gsa.gov/travel/perdiem/v2/rates/conus/lodging/2026",
        "DataGov_v4"  : "https://api.gsa.gov/technology/datagov/v4/search?q=climate",
        "CALC_Rates"  : "https://api.gsa.gov/acquisition/calc/v3/api/ceilingrates/?q=engineer",
        "Analytics"   : "https://api.gsa.gov/analytics/dap/v2/reports/site/data",
        "SAM_Entity"  : "https://api.sam.gov/entity-information/v3/entities?ueiSAM=VQE1VLLCX2N4"
    ];

    size_t totalBytes = 0;
    foreach (name, url; endpoints) {
        try {
            auto client = HTTP(url);
            if (name == "SAM_Entity") {
                client.addRequestHeader("x-api-key", "SAM-83324032-b7c5-4832-860f-7339d8ac54c6");
            } else {
                client.addRequestHeader("x-api-key", "DEMO_KEY");
            }
            client.addRequestHeader("Accept", "application/json");
            
            ubyte[] responseData;
            client.onReceive = (ubyte[] data) {
                responseData ~= data;
                return data.length;
            };
            client.perform();
            totalBytes += responseData.length;
            writefln("[OK] %-12s -> %s bytes", name, responseData.length);
        } catch (Exception e) {
            writefln("[ERR] %-11s -> %s", name, e.msg);
        }
    }
    writefln("Total payload fetched: %s bytes", totalBytes);

    int w = 120, h = 64;
    ubyte[] raw;
    foreach (y; 0..h) {
        foreach (x; 0..w) {
            ubyte v = 0;
            double b = ((x-56.0)*(x-56.0))/(24.0*24.0) + ((y-38.0)*(y-38.0))/(9.0*9.0);
            if (b < 1) v = 255;
            if (sqrt(cast(double)((x-82)*(x-82) + (y-36)*(y-36))) < 9) v = 255;
            if (x >= 44 && x <= 68 && y >= 26 && y <= 28) v = 255;
            if (sqrt(cast(double)((x-79)*(x-79) + (y-33)*(y-33))) < 1.5) v = 0;
            if (sqrt(cast(double)((x-87)*(x-87) + (y-33)*(y-33))) < 1.5) v = 0;
            if (x >= 42 && x <= 46 && y >= 44 && y <= 52) v = 255;
            if (x >= 54 && x <= 58 && y >= 44 && y <= 52) v = 255;
            if (x >= 66 && x <= 70 && y >= 44 && y <= 52) v = 255;
            double ty = 38 + 4 * sin((x - 14) * 0.2);
            if (x >= 14 && x <= 34 && abs(y - ty) < 3) v = 255;
            if (sqrt(cast(double)((x-50)*(x-50) + (y-38)*(y-38))) < 1.5) v = 0;
            if (sqrt(cast(double)((x-62)*(x-62) + (y-38)*(y-38))) < 1.5) v = 0;
            raw ~= v;
        }
    }
    ubyte[] header = cast(ubyte[])"XIMG" ~ [cast(ubyte)1, cast(ubyte)1];
    header ~= nativeToLittleEndian(cast(int)w);
    header ~= nativeToLittleEndian(cast(int)h);
    auto comp = compress(raw);
    std.file.write("rm63.ximg", header ~ comp);
    std.file.write("rm63.raw", raw);
    writefln("made rm63.ximg %s bytes, raw %s bytes", header.length + comp.length, raw.length);
}
EOF

cp ~/index.html/Main.d ~/index.html/Main.W
rdmd ~/index.html/Main.d
git add Main.d Main.W rm63.ximg rm63.raw
git commit -m "Successfully integrated SAM.gov entity API and updated rm63.ximg assets"
git push
cat << 'EOF' > ~/index.html/Main.d
import std.stdio;
import std.file;
import std.zlib;
import std.bitmanip;
import std.math;
import std.net.curl;
import std.json;
import std.process : environment;
import std.digest.sha;

void main() {
    string samKey = environment.get("SAM_API_KEY", "SAM-83324032-b7c5-4832-860f-7339d8ac54c6");
    string gsaKey = environment.get("GSA_API_KEY", "DEMO_KEY");

    string[string] endpoints = [
        "SAM_Entity" : "https://api.sam.gov/entity-information/v3/entities?ueiSAM=VQE1VLLCX2N4",
        "SAM_Opps"   : "https://api.sam.gov/opportunities/v2/search?limit=5&postedFrom=01/01/2026&postedTo=11/17/2026",
        "PerDiem"    : "https://api.gsa.gov/travel/perdiem/v2/rates/conus/lodging/2026"
    ];

    ubyte[] combinedPayload;
    bool samActive = false;

    foreach (name, url; endpoints) {
        try {
            auto client = HTTP(url);
            client.addRequestHeader("x-api-key", name.length >= 4 && name[0..4] == "SAM_" ? samKey : gsaKey);
            client.addRequestHeader("Accept", "application/json");

            ubyte[] responseData;
            client.onReceive = (ubyte[] data) {
                responseData ~= data;
                return data.length;
            };
            client.perform();

            auto status = client.statusLine.code;
            if (status == 200) {
                combinedPayload ~= responseData;
                writefln("[200 OK]  %-11s -> %s bytes", name, responseData.length);

                if (name == "SAM_Entity") {
                    auto parsed = parseJSON(cast(string)responseData);
                    if ("entityData" in parsed && parsed["entityData"].array.length > 0) {
                        auto regStatus = parsed["entityData"][0]["entityRegistration"]["registrationStatus"].str;
                        samActive = (regStatus == "Active");
                        writefln("          Entity Status: %s", regStatus);
                    }
                }
            } else {
                writefln("[%d ERR] %-11s -> %s", status, name, cast(string)responseData);
            }
        } catch (Exception e) {
            writefln("[FAIL]    %-11s -> %s", name, e.msg);
        }
    }

    auto digest = sha256Of(combinedPayload);
    writefln("Valid payload: %s bytes | SHA-256: %s", combinedPayload.length, toHexString(digest));

    int w = 120, h = 64;
    ubyte[] raw;
    foreach (y; 0..h) {
        foreach (x; 0..w) {
            ubyte v = 0;
            double b = ((x-56.0)*(x-56.0))/(24.0*24.0) + ((y-38.0)*(y-38.0))/(9.0*9.0);
            if (b < 1) v = 255;
            if (sqrt(cast(double)((x-82)*(x-82) + (y-36)*(y-36))) < 9) v = 255;
            if (x >= 44 && x <= 68 && y >= 26 && y <= 28) v = 255;
            if (sqrt(cast(double)((x-79)*(x-79) + (y-33)*(y-33))) < 1.5) v = 0;
            if (sqrt(cast(double)((x-87)*(x-87) + (y-33)*(y-33))) < 1.5) v = 0;
            if (x >= 42 && x <= 46 && y >= 44 && y <= 52) v = 255;
            if (x >= 54 && x <= 58 && y >= 44 && y <= 52) v = 255;
            if (x >= 66 && x <= 70 && y >= 44 && y <= 52) v = 255;
            double ty = 38 + 4 * sin((x - 14) * 0.2);
            if (x >= 14 && x <= 34 && abs(y - ty) < 3) v = 255;
            if (sqrt(cast(double)((x-50)*(x-50) + (y-38)*(y-38))) < 1.5) v = 0;
            if (sqrt(cast(double)((x-62)*(x-62) + (y-38)*(y-38))) < 1.5) v = 0;

            if (x >= 2 && x <= 5 && y >= 2 && y <= 5) {
                v = samActive ? 255 : 64;
            }
            if (y == 63 && x < 32) {
                v = digest[x];
            }
            raw ~= v;
        }
    }

    ubyte[] header = cast(ubyte[])"XIMG" ~ [cast(ubyte)1, cast(ubyte)1];
    header ~= nativeToLittleEndian(cast(int)w);
    header ~= nativeToLittleEndian(cast(int)h);
    auto comp = compress(raw);
    std.file.write("rm63.ximg", header ~ comp);
    std.file.write("rm63.raw", raw);
    writefln("Wrote rm63.ximg (%s bytes) and rm63.raw (%s bytes)", header.length + comp.length, raw.length);
}
EOF

cp ~/index.html/Main.d ~/index.html/Main.W
rdmd ~/index.html/Main.d
git add Main.d Main.W rm63.ximg rm63.raw
git commit -m "Integrated SAM.gov Entity and Opps APIs with SHA-256 payload embedding and status checks"
git push
git status
rm -f make*_tool make*_tool.o ximg_tool_d ximg_tool_d.o
git clean -fd
cat << 'EOF' > ~/index.html/.gitignore
make*_tool
make*_tool.o
ximg_tool_d
ximg_tool_d.o
*.o
*.raw
EOF

cat << 'EOF' > ~/index.html/.gitignore
make*_tool
make*_tool.o
ximg_tool_d
ximg_tool_d.o
*.o
*.raw
EOF

git status
git add .gitignore
git commit -m "Add .gitignore to exclude build binaries and raw assets"
git push
mkdir -p .github/workflows
cat << 'EOF' > .github/workflows/h0land.yml
name: Federal API & Asset Pipeline

on:
  push:
    branches: [ main ]
  schedule:
    - cron: '0 0 * * *'
  workflow_dispatch:

jobs:
  build-pipeline:
    runs-on: ubuntu-latest
    
    permissions:
      contents: write

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Set up D programming language (LDC / DMD)
        uses: dlang-community/setup-dlang@v1
        with:
          compiler: ldc-latest

      - name: Compile and Execute Pipeline
        env:
          SAM_API_KEY: ${{ secrets.SAM_API_KEY }}
          GSA_API_KEY: ${{ secrets.GSA_API_KEY }}
        run: |
          rdmd Main.d

      - name: Commit and push updated rm63.ximg asset
        run: |
          git config --global user.name "github-actions[bot]"
          git config --global user.email "github-actions[bot]@users.noreply.github.com"
          git add rm63.ximg
          git diff --quiet && git diff --staged --quiet || (git commit -m "Auto-update rm63.ximg asset via GitHub Actions [skip ci]" && git push)
EOF

git add .github/workflows/h0land.yml && git commit -m "Add automated h0land workflow" && git push
gh run list --workflow=h0land.yml --limit 3
cat << 'EOF' > ~/index.html/Main.d
import std.stdio;
import std.file;
import std.zlib;
import std.bitmanip;
import std.math;
import std.net.curl;
import std.json;
import std.process : environment;
import std.digest.sha;

void main() {
    string samKey = environment.get("SAM_API_KEY", "SAM-83324032-b7c5-4832-860f-7339d8ac54c6");
    string gsaKey = environment.get("GSA_API_KEY", "DEMO_KEY");

    string[string] endpoints = [
        "SAM_Entity" : "https://api.sam.gov/entity-information/v3/entities?ueiSAM=VQE1VLLCX2N4",
        "SAM_Opps"   : "https://api.sam.gov/opportunities/v2/search?limit=5&postedFrom=01/01/2026&postedTo=11/17/2026",
        "PerDiem"    : "https://api.gsa.gov/travel/perdiem/v2/rates/conus/lodging/2026"
    ];

    ubyte[] combinedPayload;
    bool samActive = false;
    string regStatus = "Unknown";
    string expDate = "Unknown";
    string cageCode = "Unknown";
    string[] naicsList;

    foreach (name, url; endpoints) {
        try {
            auto client = HTTP(url);
            client.addRequestHeader("x-api-key", name.length >= 4 && name[0..4] == "SAM_" ? samKey : gsaKey);
            client.addRequestHeader("Accept", "application/json");

            ubyte[] responseData;
            client.onReceive = (ubyte[] data) {
                responseData ~= data;
                return data.length;
            };
            client.perform();

            auto status = client.statusLine.code;
            if (status == 200) {
                combinedPayload ~= responseData;
                writefln("[200 OK]  %-11s -> %s bytes", name, responseData.length);

                if (name == "SAM_Entity") {
                    auto parsed = parseJSON(cast(string)responseData);
                    if ("entityData" in parsed && parsed["entityData"].array.length > 0) {
                        auto ent = parsed["entityData"][0];
                        auto reg = ent["entityRegistration"];
                        regStatus = reg["registrationStatus"].str;
                        expDate   = ("registrationExpirationDate" in reg) ? reg["registrationExpirationDate"].str : "N/A";
                        cageCode  = ("cageCode" in reg) ? reg["cageCode"].str : "N/A";
                        samActive = (regStatus == "Active");

                        if ("assertions" in ent && "goodsAndServices" in ent["assertions"] && "naicsList" in ent["assertions"]["goodsAndServices"]) {
                            foreach (item; ent["assertions"]["goodsAndServices"]["naicsList"].array) {
                                if ("naicsCode" in item) {
                                    naicsList ~= item["naicsCode"].str;
                                }
                            }
                        }
                        writefln("          Entity: %s | CAGE: %s | Expires: %s | NAICS: %s", regStatus, cageCode, expDate, naicsList);
                    }
                }
            } else {
                writefln("[%d ERR] %-11s -> %s", status, name, cast(string)responseData);
            }
        } catch (Exception e) {
            writefln("[FAIL]    %-11s -> %s", name, e.msg);
        }
    }

    auto digest = sha256Of(combinedPayload);
    string hexDigest = toHexString(digest).idup;
    writefln("Valid payload: %s bytes | SHA-256: %s", combinedPayload.length, hexDigest);

    // Write structured sam_status.json manifest
    JSONValue manifest = JSONValue([
        "uei": JSONValue("VQE1VLLCX2N4"),
        "cage": JSONValue(cageCode),
        "status": JSONValue(regStatus),
        "expirationDate": JSONValue(expDate),
        "naics": JSONValue(naicsList),
        "payloadBytes": JSONValue(combinedPayload.length),
        "sha256": JSONValue(hexDigest)
    ]);
    std.file.write("sam_status.json", manifest.toPrettyString() ~ "\n");

    // Generate deterministic rm63.ximg asset
    int w = 120, h = 64;
    ubyte[] raw;
    foreach (y; 0..h) {
        foreach (x; 0..w) {
            ubyte v = 0;
            double b = ((x-56.0)*(x-56.0))/(24.0*24.0) + ((y-38.0)*(y-38.0))/(9.0*9.0);
            if (b < 1) v = 255;
            if (sqrt(cast(double)((x-82)*(x-82) + (y-36)*(y-36))) < 9) v = 255;
            if (x >= 44 && x <= 68 && y >= 26 && y <= 28) v = 255;
            if (sqrt(cast(double)((x-79)*(x-79) + (y-33)*(y-33))) < 1.5) v = 0;
            if (sqrt(cast(double)((x-87)*(x-87) + (y-33)*(y-33))) < 1.5) v = 0;
            if (x >= 42 && x <= 46 && y >= 44 && y <= 52) v = 255;
            if (x >= 54 && x <= 58 && y >= 44 && y <= 52) v = 255;
            if (x >= 66 && x <= 70 && y >= 44 && y <= 52) v = 255;
            double ty = 38 + 4 * sin((x - 14) * 0.2);
            if (x >= 14 && x <= 34 && abs(y - ty) < 3) v = 255;
            if (sqrt(cast(double)((x-50)*(x-50) + (y-38)*(y-38))) < 1.5) v = 0;
            if (sqrt(cast(double)((x-62)*(x-62) + (y-38)*(y-38))) < 1.5) v = 0;

            if (x >= 2 && x <= 5 && y >= 2 && y <= 5) {
                v = samActive ? 255 : 64;
            }
            if (y == 63 && x < 32) {
                v = digest[x];
            }
            raw ~= v;
        }
    }

    ubyte[] header = cast(ubyte[])"XIMG" ~ [cast(ubyte)1, cast(ubyte)1];
    header ~= nativeToLittleEndian(cast(int)w);
    header ~= nativeToLittleEndian(cast(int)h);
    auto comp = compress(raw);
    std.file.write("rm63.ximg", header ~ comp);
    std.file.write("rm63.raw", raw);
    writefln("Wrote rm63.ximg (%s bytes) and sam_status.json", header.length + comp.length);
}
EOF

cp ~/index.html/Main.d ~/index.html/Main.W
sed -i 's/git add rm63.ximg/git add rm63.ximg sam_status.json/' ~/index.html/.github/workflows/h0land.yml
rdmd ~/index.html/Main.d
export SAM_API_KEY="SAM-83324032-b7c5-4832-860f-7339d8ac54c6"
rdmd ~/index.html/Main.d
cat << 'EOF' > ~/index.html/Main.d
import std.stdio;
import std.file;
import std.zlib;
import std.bitmanip;
import std.math;
import std.net.curl;
import std.json;
import std.process : environment;
import std.digest.sha;

void main() {
    string samKey = environment.get("SAM_API_KEY", "SAM-83324032-b7c5-4832-860f-7339d8ac54c6");
    string gsaKey = environment.get("GSA_API_KEY", "DEMO_KEY");

    string[string] endpoints = [
        "SAM_Entity" : "https://api.sam.gov/entity-information/v3/entities?ueiSAM=VQE1VLLCX2N4",
        "SAM_Opps"   : "https://api.sam.gov/opportunities/v2/search?limit=5&postedFrom=01/01/2026&postedTo=11/17/2026",
        "PerDiem"    : "https://api.gsa.gov/travel/perdiem/v2/rates/conus/lodging/2026"
    ];

    ubyte[] combinedPayload;
    bool samActive = false;
    string regStatus = "Unknown";
    string expDate = "Unknown";
    string cageCode = "Unknown";
    string[] naicsList;

    foreach (name, url; endpoints) {
        try {
            // Append api_key query parameter for SAM.gov endpoints
            string finalUrl = url;
            if (name.length >= 4 && name[0..4] == "SAM_") {
                finalUrl ~= (url.indexOf('?') >= 0 ? "&" : "?") ~ "api_key=" ~ samKey;
            } else {
                finalUrl ~= (url.indexOf('?') >= 0 ? "&" : "?") ~ "api_key=" ~ gsaKey;
            }

            auto client = HTTP(finalUrl);
            client.addRequestHeader("x-api-key", name.length >= 4 && name[0..4] == "SAM_" ? samKey : gsaKey);
            client.addRequestHeader("Accept", "application/json");

            ubyte[] responseData;
            client.onReceive = (ubyte[] data) {
                responseData ~= data;
                return data.length;
            };
            client.perform();

            auto status = client.statusLine.code;
            if (status == 200) {
                combinedPayload ~= responseData;
                writefln("[200 OK]  %-11s -> %s bytes", name, responseData.length);

                if (name == "SAM_Entity") {
                    auto parsed = parseJSON(cast(string)responseData);
                    if ("entityData" in parsed && parsed["entityData"].array.length > 0) {
                        auto ent = parsed["entityData"][0];
                        auto reg = ent["entityRegistration"];
                        regStatus = reg["registrationStatus"].str;
                        expDate   = ("registrationExpirationDate" in reg) ? reg["registrationExpirationDate"].str : "N/A";
                        cageCode  = ("cageCode" in reg) ? reg["cageCode"].str : "N/A";
                        samActive = (regStatus == "Active");

                        if ("assertions" in ent && "goodsAndServices" in ent["assertions"] && "naicsList" in ent["assertions"]["goodsAndServices"]) {
                            foreach (item; ent["assertions"]["goodsAndServices"]["naicsList"].array) {
                                if ("naicsCode" in item) {
                                    naicsList ~= item["naicsCode"].str;
                                }
                            }
                        }
                        writefln("          Entity: %s | CAGE: %s | Expires: %s", regStatus, cageCode, expDate);
                    }
                }
            } else {
                writefln("[%d ERR] %-11s -> %s", status, name, cast(string)responseData);
            }
        } catch (Exception e) {
            writefln("[FAIL]    %-11s -> %s", name, e.msg);
        }
    }

    auto digest = sha256Of(combinedPayload);
    string hexDigest = toHexString(digest).idup;
    writefln("Valid payload: %s bytes | SHA-256: %s", combinedPayload.length, hexDigest);

    JSONValue manifest = JSONValue([
        "uei": JSONValue("VQE1VLLCX2N4"),
        "cage": JSONValue(cageCode),
        "status": JSONValue(regStatus),
        "expirationDate": JSONValue(expDate),
        "naics": JSONValue(naicsList),
        "payloadBytes": JSONValue(combinedPayload.length),
        "sha256": JSONValue(hexDigest)
    ]);
    std.file.write("sam_status.json", manifest.toPrettyString() ~ "\n");

    int w = 120, h = 64;
    ubyte[] raw;
    foreach (y; 0..h) {
        foreach (x; 0..w) {
            ubyte v = 0;
            double b = ((x-56.0)*(x-56.0))/(24.0*24.0) + ((y-38.0)*(y-38.0))/(9.0*9.0);
            if (b < 1) v = 255;
            if (sqrt(cast(double)((x-82)*(x-82) + (y-36)*(y-36))) < 9) v = 255;
            if (x >= 44 && x <= 68 && y >= 26 && y <= 28) v = 255;
            if (sqrt(cast(double)((x-79)*(x-79) + (y-33)*(y-33))) < 1.5) v = 0;
            if (sqrt(cast(double)((x-87)*(x-87) + (y-33)*(y-33))) < 1.5) v = 0;
            if (x >= 42 && x <= 46 && y >= 44 && y <= 52) v = 255;
            if (x >= 54 && x <= 58 && y >= 44 && y <= 52) v = 255;
            if (x >= 66 && x <= 70 && y >= 44 && y <= 52) v = 255;
            double ty = 38 + 4 * sin((x - 14) * 0.2);
            if (x >= 14 && x <= 34 && abs(y - ty) < 3) v = 255;
            if (sqrt(cast(double)((x-50)*(x-50) + (y-38)*(y-38))) < 1.5) v = 0;
            if (sqrt(cast(double)((x-62)*(x-62) + (y-38)*(y-38))) < 1.5) v = 0;

            if (x >= 2 && x <= 5 && y >= 2 && y <= 5) {
                v = samActive ? 255 : 64;
            }
            if (y == 63 && x < 32) {
                v = digest[x];
            }
            raw ~= v;
        }
    }

    ubyte[] header = cast(ubyte[])"XIMG" ~ [cast(ubyte)1, cast(ubyte)1];
    header ~= nativeToLittleEndian(cast(int)w);
    header ~= nativeToLittleEndian(cast(int)h);
    auto comp = compress(raw);
    std.file.write("rm63.ximg", header ~ comp);
    std.file.write("rm63.raw", raw);
    writefln("Wrote rm63.ximg (%s bytes) and sam_status.json", header.length + comp.length);
}
EOF

cp ~/index.html/Main.d ~/index.html/Main.W
export SAM_API_KEY="SAM-83324032-b7c5-4832-860f-7339d8ac54c6"
rdmd ~/index.html/Main.d
cat << 'EOF' > ~/index.html/Main.d
import std.stdio;
import std.file;
import std.zlib;
import std.bitmanip;
import std.math;
import std.net.curl;
import std.json;
import std.string;
import std.process : environment;
import std.digest.sha;

void main() {
    string samKey = environment.get("SAM_API_KEY", "SAM-83324032-b7c5-4832-860f-7339d8ac54c6");
    string gsaKey = environment.get("GSA_API_KEY", "DEMO_KEY");

    string[string] endpoints = [
        "SAM_Entity" : "https://api.sam.gov/entity-information/v3/entities?ueiSAM=VQE1VLLCX2N4",
        "SAM_Opps"   : "https://api.sam.gov/opportunities/v2/search?limit=5&postedFrom=01/01/2026&postedTo=11/17/2026",
        "PerDiem"    : "https://api.gsa.gov/travel/perdiem/v2/rates/conus/lodging/2026"
    ];

    ubyte[] combinedPayload;
    bool samActive = false;
    string regStatus = "Unknown";
    string expDate = "Unknown";
    string cageCode = "Unknown";
    string[] naicsList;

    foreach (name, url; endpoints) {
        try {
            string finalUrl = url;
            if (name.length >= 4 && name[0..4] == "SAM_") {
                finalUrl ~= (url.indexOf('?') >= 0 ? "&" : "?") ~ "api_key=" ~ samKey;
            } else {
                finalUrl ~= (url.indexOf('?') >= 0 ? "&" : "?") ~ "api_key=" ~ gsaKey;
            }

            auto client = HTTP(finalUrl);
            client.addRequestHeader("x-api-key", name.length >= 4 && name[0..4] == "SAM_" ? samKey : gsaKey);
            client.addRequestHeader("Accept", "application/json");

            ubyte[] responseData;
            client.onReceive = (ubyte[] data) {
                responseData ~= data;
                return data.length;
            };
            client.perform();

            auto status = client.statusLine.code;
            if (status == 200) {
                combinedPayload ~= responseData;
                writefln("[200 OK]  %-11s -> %s bytes", name, responseData.length);

                if (name == "SAM_Entity") {
                    auto parsed = parseJSON(cast(string)responseData);
                    if ("entityData" in parsed && parsed["entityData"].array.length > 0) {
                        auto ent = parsed["entityData"][0];
                        auto reg = ent["entityRegistration"];
                        regStatus = reg["registrationStatus"].str;
                        expDate   = ("registrationExpirationDate" in reg) ? reg["registrationExpirationDate"].str : "N/A";
                        cageCode  = ("cageCode" in reg) ? reg["cageCode"].str : "N/A";
                        samActive = (regStatus == "Active");

                        if ("assertions" in ent && "goodsAndServices" in ent["assertions"] && "naicsList" in ent["assertions"]["goodsAndServices"]) {
                            foreach (item; ent["assertions"]["goodsAndServices"]["naicsList"].array) {
                                if ("naicsCode" in item) {
                                    naicsList ~= item["naicsCode"].str;
                                }
                            }
                        }
                        writefln("          Entity: %s | CAGE: %s | Expires: %s", regStatus, cageCode, expDate);
                    }
                }
            } else {
                writefln("[%d ERR] %-11s -> %s", status, name, cast(string)responseData);
            }
        } catch (Exception e) {
            writefln("[FAIL]    %-11s -> %s", name, e.msg);
        }
    }

    auto digest = sha256Of(combinedPayload);
    string hexDigest = toHexString(digest).idup;
    writefln("Valid payload: %s bytes | SHA-256: %s", combinedPayload.length, hexDigest);

    JSONValue manifest = JSONValue([
        "uei": JSONValue("VQE1VLLCX2N4"),
        "cage": JSONValue(cageCode),
        "status": JSONValue(regStatus),
        "expirationDate": JSONValue(expDate),
        "naics": JSONValue(naicsList),
        "payloadBytes": JSONValue(combinedPayload.length),
        "sha256": JSONValue(hexDigest)
    ]);
    std.file.write("sam_status.json", manifest.toPrettyString() ~ "\n");

    int w = 120, h = 64;
    ubyte[] raw;
    foreach (y; 0..h) {
        foreach (x; 0..w) {
            ubyte v = 0;
            double b = ((x-56.0)*(x-56.0))/(24.0*24.0) + ((y-38.0)*(y-38.0))/(9.0*9.0);
            if (b < 1) v = 255;
            if (sqrt(cast(double)((x-82)*(x-82) + (y-36)*(y-36))) < 9) v = 255;
            if (x >= 44 && x <= 68 && y >= 26 && y <= 28) v = 255;
            if (sqrt(cast(double)((x-79)*(x-79) + (y-33)*(y-33))) < 1.5) v = 0;
            if (sqrt(cast(double)((x-87)*(x-87) + (y-33)*(y-33))) < 1.5) v = 0;
            if (x >= 42 && x <= 46 && y >= 44 && y <= 52) v = 255;
            if (x >= 54 && x <= 58 && y >= 44 && y <= 52) v = 255;
            if (x >= 66 && x <= 70 && y >= 44 && y <= 52) v = 255;
            double ty = 38 + 4 * sin((x - 14) * 0.2);
            if (x >= 14 && x <= 34 && abs(y - ty) < 3) v = 255;
            if (sqrt(cast(double)((x-50)*(x-50) + (y-38)*(y-38))) < 1.5) v = 0;
            if (sqrt(cast(double)((x-62)*(x-62) + (y-38)*(y-38))) < 1.5) v = 0;

            if (x >= 2 && x <= 5 && y >= 2 && y <= 5) {
                v = samActive ? 255 : 64;
            }
            if (y == 63 && x < 32) {
                v = digest[x];
            }
            raw ~= v;
        }
    }

    ubyte[] header = cast(ubyte[])"XIMG" ~ [cast(ubyte)1, cast(ubyte)1];
    header ~= nativeToLittleEndian(cast(int)w);
    header ~= nativeToLittleEndian(cast(int)h);
    auto comp = compress(raw);
    std.file.write("rm63.ximg", header ~ comp);
    std.file.write("rm63.raw", raw);
    writefln("Wrote rm63.ximg (%s bytes) and sam_status.json", header.length + comp.length);
}
EOF

export SAM_API_KEY="SAM-83324032-b7c5-4832-860f-7339d8ac54c6"
rdmd ~/index.html/Main.d
cat sam_status.json
git add Main.d sam_status.json .github/workflows/h0land.yml
git commit -m "Update Main.d pipeline for robust SAM.gov parsing and JSON manifest output"
git push
git pull --rebase origin main
git push
git stash
git pull --rebase origin main
git stash pop
git push
rm -f Main.W rm63.raw
git status
git add -u
git commit -m "Clean up working directory artifacts"
git push
cat > make64.d << 'EOF'
import std.stdio;
import std.file;
import std.zlib;
import std.bitmanip;
import std.math;

void main() {
    int w = 120, h = 64;
    ubyte[] raw;
    foreach (y; 0..h) {
        foreach (x; 0..w) {
            ubyte v = 0;
            // body: big ellipse - fat toad
            double b = ((x-56.0)*(x-56.0))/(28.0*28.0) + ((y-38.0)*(y-38.0))/(14.0*14.0);
            if (b < 1) v = 255;
            // head: wide circle right - merged with body
            if (sqrt(cast(double)((x-80)*(x-80) + (y-34)*(y-34))) < 10) v = 255;
            // warts: black dots all over
            if (sqrt(cast(double)((x-44)*(x-44) + (y-30)*(y-30))) < 2) v = 0;
            if (sqrt(cast(double)((x-56)*(x-56) + (y-34)*(y-34))) < 2) v = 0;
            if (sqrt(cast(double)((x-66)*(x-66) + (y-40)*(y-40))) < 2) v = 0;
            if (sqrt(cast(double)((x-50)*(x-50) + (y-44)*(y-44))) < 2) v = 0;
            // eyes: 2 big bumps on top
            if (sqrt(cast(double)((x-76)*(x-76) + (y-24)*(y-24))) < 4) v = 255;
            if (sqrt(cast(double)((x-76)*(x-76) + (y-24)*(y-24))) < 1.5) v = 0;
            if (sqrt(cast(double)((x-86)*(x-86) + (y-24)*(y-24))) < 4) v = 255;
            if (sqrt(cast(double)((x-86)*(x-86) + (y-24)*(y-24))) < 1.5) v = 0;
            // legs: 2 front + 2 back - squat
            if (x >= 36 && x <= 44 && y >= 46 && y <= 54) v = 255;
            if (x >= 64 && x <= 72 && y >= 46 && y <= 54) v = 255;
            // mouth: bar
            if (x >= 78 && x <= 88 && y >= 38 && y <= 40) v = 0;
            raw ~= v;
        }
    }
    ubyte[] header = cast(ubyte[])"XIMG" ~ [cast(ubyte)1, cast(ubyte)1];
    header ~= nativeToLittleEndian(cast(int)w);
    header ~= nativeToLittleEndian(cast(int)h);
    auto comp = compress(raw);
    std.file.write("rm64.ximg", header ~ comp);
    std.file.write("rm64.raw", raw);
    writefln("made rm64.ximg %s bytes, raw %s bytes", header.length + comp.length, raw.length);
}
EOF

cp make64.d MAIN.P
/usr/bin/ldc2 make64.d -of=make64_tool
./make64_tool
ls -lh rm64.* MAIN.P
cp MAIN.P main.e
cp MAIN.P main.vala
cp MAIN.P main.vapi
cp MAIN.P Main.W
ls -lh MAIN.P main.e main.vala main.vapi Main.W
git add rm64.ximg rm64.raw make64.d MAIN.P main.e main.vala main.vapi Main.W
git commit -m "Add rm64.ximg toad in D + MAIN.P + main.e + main.vala + main.vapi + Main.W"
git push
sed -i 's/git add rm63.ximg sam_status.json/git add rm63.ximg rm64.ximg sam_status.json/' ~/index.html/.github/workflows/h0land.yml
git add .github/workflows/h0land.yml
git commit -m "Include rm64.ximg in automated GitHub Actions workflow deployment"
git push
rdmd make64.d
ls -lh rm64.ximg
git add rm64.ximg
git commit -m "Update rm64.ximg build artifact"
git push
cat MAIN.LIB
cat << 'EOF' > parse_lib.d
import std.stdio;
import std.file;
import std.string;
import std.array;
import std.conv;

void main() {
    if (!exists("MAIN.LIB")) {
        writeln("MAIN.LIB not found.");
        return;
    }

    string content = readText("MAIN.LIB");
    writeln("Loaded MAIN.LIB successfully. Parsing matrix mappings...");

    foreach (line; lineSplitter(content)) {
        string trimmed = strip(line);
        if (trimmed.startsWith("DOMAIN =")) {
            writeln("Domain target: ", strip(trimmed[8..$]));
        } else if (trimmed.startsWith("TRAFO =")) {
            writeln("Transformation flow: ", strip(trimmed[7..$]));
        }
    }
}
EOF

rdmd parse_lib.d
cat << 'EOF' > FAT77.d
import std.stdio;
import std.file;
import std.string;
import std.array;
import std.conv;

void main(string[] args) {
    writeln("Initializing FAT77 build pipeline...");

    enum size_t SECTOR_SIZE = 512;
    enum size_t TOTAL_SECTORS = 32;
    enum size_t IMAGE_SIZE = SECTOR_SIZE * TOTAL_SECTORS;

    ubyte[] diskImage = new ubyte[IMAGE_SIZE];
    diskImage[] = 0x00;

    string signature = "FAT77-BOOT-SIGNATURE";
    ubyte[] sigBytes = cast(ubyte[]) signature;
    diskImage[0 .. sigBytes.length] = sigBytes[];

    string outputFilename = "fat77.img";
    std.file.write(outputFilename, diskImage);

    writeln("Successfully generated ", outputFilename, " (Size: ", IMAGE_SIZE, " bytes).");
}
EOF

rdmd FAT77.d
ls -lh fat77.img
cat << 'EOF' > FAT77.d
import std.stdio;
import std.file;
import std.string;
import std.array;
import std.conv;

void main(string[] args) {
    writeln("Reading MAIN.LIB for FAT77 integration...");

    if (!exists("MAIN.LIB")) {
        writeln("Error: MAIN.LIB not found.");
        return;
    }

    string libContent = readText("MAIN.LIB");
    string domain = "trafo.com";
    string trafoFlow = "main -> trafo.com -> zudus.lib";

    foreach (line; lineSplitter(libContent)) {
        string trimmed = strip(line);
        if (trimmed.startsWith("DOMAIN =")) {
            domain = strip(trimmed[8..$]);
        } else if (trimmed.startsWith("TRAFO =")) {
            trafoFlow = strip(trimmed[7..$]);
        }
    }

    writeln("Parsed Domain: ", domain);
    writeln("Parsed Flow: ", trafoFlow);

    enum size_t SECTOR_SIZE = 512;
    enum size_t TOTAL_SECTORS = 32;
    enum size_t IMAGE_SIZE = SECTOR_SIZE * TOTAL_SECTORS;

    ubyte[] diskImage = new ubyte[IMAGE_SIZE];
    diskImage[] = 0x00;

    string headerPayload = "FAT77-SIG|DOMAIN:" ~ domain ~ "|TRAFO:" ~ trafoFlow;
    ubyte[] headerBytes = cast(ubyte[]) headerPayload;

    if (headerBytes.length > SECTOR_SIZE) {
        headerBytes = headerBytes[0 .. SECTOR_SIZE];
    }

    diskImage[0 .. headerBytes.length] = headerBytes[];

    string outputFilename = "fat77.img";
    std.file.write(outputFilename, diskImage);

    writeln("Successfully generated ", outputFilename, " with embedded MAIN.LIB metadata (Size: ", IMAGE_SIZE, " bytes).");
}
EOF

rdmd FAT77.d
ls -lh fat77.img
git add FAT77.d fat77.img MAIN.LIB parse_lib.d
git commit -m "Add FAT77 build script, embedded MAIN.LIB metadata, and generated image"
git push
git add .github/workflows/fat77.yml
git commit -m "Add FAT77 GitHub Actions workflow for automated build and validation"
git push
mkdir -p .github/workflows
cat << 'EOF' > .github/workflows/fat77.yml
name: FAT77 Build and Validate

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Install LDC (D programming language compiler)
        uses: dlang-community/setup-dlang@v1
        with:
          compiler: ldc-latest

      - name: Verify MAIN.LIB and parse
        run: |
          rdmd parse_lib.d

      - name: Build FAT77 Image
        run: |
          rdmd FAT77.d
          ls -lh fat77.img

      - name: Validate Generated Image Size & Header
        run: |
          python3 -c "
          with open('fat77.img', 'rb') as f:
              data = f.read()
          assert len(data) == 16384, 'Incorrect image size!'
          header = data[:100].decode('utf-8', errors='ignore')
          print('Verified image header:', header)
          assert 'FAT77-SIG' in header, 'Missing FAT77 signature!'
          "
EOF

git add .github/workflows/fat77.yml
git commit -m "Add FAT77 GitHub Actions workflow for automated build and validation"
git push
cat << 'EOF' > FAT77.d
import std.stdio;
import std.file;
import std.string;
import std.array;
import std.conv;

void main(string[] args) {
    writeln("Initializing Advanced FAT77 Build Pipeline...");

    if (!exists("MAIN.LIB")) {
        writeln("Error: MAIN.LIB not found.");
        return;
    }

    string libContent = readText("MAIN.LIB");
    string domain = "trafo.com";
    string trafoFlow = "main -> trafo.com -> zudus.lib";

    foreach (line; lineSplitter(libContent)) {
        string trimmed = strip(line);
        if (trimmed.startsWith("DOMAIN =")) {
            domain = strip(trimmed[8..$]);
        } else if (trimmed.startsWith("TRAFO =")) {
            trafoFlow = strip(trimmed[7..$]);
        }
    }

    enum size_t SECTOR_SIZE = 512;
    enum size_t TOTAL_SECTORS = 64;
    enum size_t IMAGE_SIZE = SECTOR_SIZE * TOTAL_SECTORS;

    ubyte[] diskImage = new ubyte[IMAGE_SIZE];
    diskImage[] = 0x00;

    string headerPayload = "FAT77-ADVANCED-SIG|DOMAIN:" ~ domain ~ "|TRAFO:" ~ trafoFlow;
    ubyte[] headerBytes = cast(ubyte[]) headerPayload;
    if (headerBytes.length > SECTOR_SIZE) {
        headerBytes = headerBytes[0 .. SECTOR_SIZE];
    }
    diskImage[0 .. headerBytes.length] = headerBytes[];

    size_t fatOffset = SECTOR_SIZE * 1;
    diskImage[fatOffset] = 0xF8;
    diskImage[fatOffset + 1] = 0xFF;
    diskImage[fatOffset + 2] = 0xFF;

    size_t dataOffset = SECTOR_SIZE * 3;
    string dataMarker = "ROOT_DIR_START";
    ubyte[] dataBytes = cast(ubyte[]) dataMarker;
    diskImage[dataOffset .. dataOffset + dataBytes.length] = dataBytes[];

    string outputFilename = "fat77.img";
    std.file.write(outputFilename, diskImage);

    writeln("Successfully generated advanced ", outputFilename);
    writeln("  - Total Size: ", IMAGE_SIZE, " bytes (", TOTAL_SECTORS, " sectors)");
}
EOF

rdmd FAT77.d
ls -lh fat77.img
cat << 'EOF' > .github/workflows/fat77.yml
name: FAT77 Build and Validate

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Install LDC (D programming language compiler)
        uses: dlang-community/setup-dlang@v1
        with:
          compiler: ldc-latest

      - name: Verify MAIN.LIB and parse
        run: |
          rdmd parse_lib.d

      - name: Build Advanced FAT77 Image
        run: |
          rdmd FAT77.d
          ls -lh fat77.img

      - name: Validate Generated Image Size & Header
        run: |
          python3 -c "
          with open('fat77.img', 'rb') as f:
              data = f.read()
          assert len(data) == 32768, f'Incorrect image size: {len(data)} bytes!'
          header = data[:100].decode('utf-8', errors='ignore')
          print('Verified image header:', header)
          assert 'FAT77-ADVANCED-SIG' in header, 'Missing advanced FAT77 signature!'
          "
EOF

git add FAT77.d fat77.img .github/workflows/fat77.yml
git commit -m "Upgrade FAT77 to 64-sector advanced layout with updated CI checks"
git push
cat << 'EOF' > app.py
import json
import os

def lambda_handler(event, context):
    """
    AWS Lambda handler for the FAT77 and Asset Pipeline API.
    Reads MAIN.LIB and returns pipeline status and configuration.
    """
    domain = "trafo.com"
    trafo_flow = "main -> trafo.com -> zudus.lib"
    
    try:
        if os.path.exists("MAIN.LIB"):
            with open("MAIN.LIB", "r") as f:
                for line in f:
                    line = line.strip()
                    if line.startswith("DOMAIN ="):
                        domain = line.split("=", 1)[1].strip()
                    elif line.startswith("TRAFO ="):
                        trafo_flow = line.split("=", 1)[1].strip()
    except Exception as e:
        print(f"Error reading MAIN.LIB: {e}")

    response_body = {
        "status": "success",
        "pipeline": "FAT77 Advanced 64-Sector Architecture",
        "domain": domain,
        "trafoFlow": trafo_flow,
        "imageSize": "32768 bytes",
        "signature": "FAT77-ADVANCED-SIG"
    }

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps(response_body)
    }
EOF

git add app.py
git commit -m "Add AWS Lambda handler for FAT77 API integration"
git push
cat << 'EOF' > template.yaml
AWSTemplateFormatVersion: '2010-09-09'
Transform: AWS::Serverless-2016-10-31
Description: >
  FAT77 and Asset Pipeline Serverless API Gateway

Globals:
  Function:
    Timeout: 5
    MemorySize: 128

Resources:
  PipelineApiFunction:
    Type: AWS::Serverless::Function
    Properties:
      CodeUri: .
      Handler: app.lambda_handler
      Runtime: python3.10
      Events:
        ApiEvent:
          Type: Api
          Properties:
            Path: /pipeline
            Method: get

Outputs:
  ApiUrl:
    Description: "API Gateway endpoint URL for Prod stage"
    Value: !Sub "https://${ServerlessRestApi}.execute-api.${AWS::Region}.amazonaws.com/Prod/pipeline/"
EOF

git add template.yaml
git commit -m "Add AWS SAM template for API Gateway endpoint configuration"
git push
# Verify against downloaded manifest properly
if grep "$TARGET_BIN" SHA256SUMS_REMOTE | sha256sum --check -; then     echo "Checksum verified. Executing automated payload...";     ./$TARGET_BIN; else     echo "ERROR: Checksum mismatch! Execution aborted for security.";     exit 1; fi
apt update && apt install nodejs npm -y
npm install -g @anthropic-ai/claude-code
claude --version
apt install nodejs npm -y
npm install -g @anthropic-ai/claude-code
apt clean
npm cache clean --force
npm install -g @anthropic-ai/claude-code
claude --version
npm install -g @anthropic-ai/claude-code --allow-scripts=@anthropic-ai/claude-code
claude --version
node $(npm root -g)/@anthropic-ai/claude-code/install.cjs
claude --version
npm uninstall -g @anthropic-ai/claude-code
npm install -g @anthropic-ai/claude-code --allow-scripts=@anthropic-ai/claude-code --force
node -p "process.platform"
cd /tmp
curl -O https://nodejs.org/dist/v22.20.0/node-v22.20.0-linux-arm64.tar.xz
tar -xJf node-v22.20.0-linux-arm64.tar.xz
export PATH=/tmp/node-v22.20.0-linux-arm64/bin:$PATH
node -p "process.platform"
npm uninstall -g @anthropic-ai/claude-code
npm install -g @anthropic-ai/claude-code --allow-scripts=@anthropic-ai/claude-code --force
claude --version
export PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/usr/local/bin
cd /tmp
rm -rf node-v22.20.0-linux-arm64*
rm -f node-v22.20.0-linux-arm64.tar.xz
df -h
apt clean
rm -rf /var/cache/apt/archives/*
npm cache clean --force
df -h
exit
cd /tmp
curl -O https://nodejs.org/dist/v22.20.0/node-v22.20.0-linux-arm64.tar.xz
tar -xJf node-v22.20.0-linux-arm64.tar.xz
export PATH=/tmp/node-v22.20.0-linux-arm64/bin:$PATH
node -p "process.platform"
exit
cd /tmp
curl -O https://nodejs.org/dist/v22.20.0/node-v22.20.0-linux-arm64.tar.xz
tar -xJf node-v22.20.0-linux-arm64.tar.xz
export PATH=/tmp/node-v22.20.0-linux-arm64/bin:$PATH
node -p "process.platform"
npm install -g @anthropic-ai/claude-code --allow-scripts=@anthropic-ai/claude-code
claude --version
mv /tmp/node-v22.20.0-linux-arm64 /opt/node
echo 'export PATH=/opt/node/bin:$PATH' >> ~/.bashrc
source ~/.bashrc
claude --version
claude
npm install -g @google/gemini-cli
gemini
mkdir -p ~/qxd-l3/sandbox && cat << 'EOF' > ~/qxd-l3/sandbox/sample.qxd
S[+]S
S[0]S
0;
S[-]S
EOF

python3 - << 'EOF'
from pathlib import Path
import sys
sys.path.insert(0, str(Path.home() / "qxd-l3"))
from qxd_eval import eval_qxd, TritState

lines = (Path.home() / "qxd-l3/sandbox/sample.qxd").read_text().splitlines()
s = TritState("0")
for line in lines:
    if line.strip():
        s = eval_qxd(line, s)
print("Sandbox result:", s)
EOF

mkdir -p ~/qxd-l3/sandbox && cd ~/qxd-l3 && cat << 'EOF' > sandbox/sample.qxd
S[+]S
S[0]S
0;
S[-]S
EOF

python3 - << 'EOF'
from pathlib import Path
import sys
sys.path.insert(0, str(Path.home() / "qxd-l3"))
from qxd_eval import eval_qxd, TritState

lines = (Path.home() / "qxd-l3/sandbox/sample.qxd").read_text().splitlines()
s = TritState("0")
for line in lines:
    if line.strip():
        s = eval_qxd(line, s)
print("Sandbox result:", s)
EOF

cat << 'EOF' > ~/qxd-l3/qxd_eval.py
#!/usr/bin/env python3
from dataclasses import dataclass
from pathlib import Path
import sys

VALID_TRITS = {"-", "0", "+"}

@dataclass
class TritState:
    value: str = "0"   # "-" | "0" | "+" (phi-Trit)
    locked: bool = False

def eval_step(expr: str, state: TritState) -> tuple[TritState, str]:
    tok = expr.strip()
    if tok == "0;":
        nxt = TritState(value=state.value, locked=True)
        return nxt, f"{tok:8} -> {nxt} (fixpoint lock)"
    if tok.startswith("S[") and tok.endswith("]S"):
        inner = tok[2:-2].strip()
        if inner not in VALID_TRITS:
            return state, f"{tok:8} -> {state} (ignored: invalid trit '{inner}')"
        if state.locked:
            return state, f"{tok:8} -> {state} (ignored: locked)"
        nxt = TritState(value=inner, locked=False)
        return nxt, f"{tok:8} -> {nxt} (asserted)"
    return state, f"{tok:8} -> {state} (ignored: unknown token)"

def eval_qxd(expr: str, state: TritState) -> TritState:
    nxt, _ = eval_step(expr, state)
    return nxt

def run_file(path: Path, trace: bool = False, initial: TritState | None = None) -> TritState:
    cur = initial if initial is not None else TritState()
    if trace:
        print(f"START    -> {cur}")
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        cur, note = eval_step(line, cur)
        if trace:
            print(note)
    return cur

if __name__ == "__main__":
    args = sys.argv[1:]
    trace = "--trace" in args
    files = [Path(a) for a in args if a != "--trace"]
    target = files[0] if files else Path("sandbox/sample.qxd")
    final = run_file(target, trace=trace)
    print("FINAL:", final)
EOF

chmod +x ~/qxd-l3/qxd_eval.py
python3 ~/qxd-l3/qxd_eval.py --trace sandbox/sample.qxd
cd ~/qxd-l3
git init -b main
git add qxd_eval.py GEMINI.md sandbox/sample.qxd
git commit -m "feat(qxd-l3): add CLI evaluator with trace mode and sample sandbox"
cd ~/qxd-l3
git remote add origin https://github.com/<your-user>/<repo>.git
git push -u origin main
curl -sI https://raw.githubusercontent.com/Colegio-San-Caio/potential-octo-garbanzo/main/CLAUDE.md
# or with GitHub CLI:
gh api repos/Colegio-San-Caio/potential-octo-garbanzo/contents/CLAUDE.md --jq '.name'
cd ~/qxd-l3
git add qxd_eval.py sandbox/sample.qxd
git commit --amend -m "feat(qxd-l3): add CLI evaluator with trace mode and sample sandbox"
git remote remove origin 2>/dev/null || true
git remote add origin https://github.com/Colegio-San-Caio/potential-octo-garbanzo.git
git push -u origin main
cd ~/qxd-l3
git config user.name "Kai Olaf Ketelhut"
git config user.email "kai@colegio-san-caio.com"
git add qxd_eval.py sandbox/sample.qxd
git commit -m "feat(qxd-l3): add CLI evaluator with trace mode and sample sandbox"
curl -sSfL https://raw.githubusercontent.com/Colegio-San-Caio/potential-octo-garbanzo/main/CLAUDE.md -o CLAUDE.md
git remote -v
git push -u origin main
cd ~/qxd-l3
git pull --rebase origin main
git push -u origin main
git add CLAUDE.md
git commit -m "docs(qxd-l3): add CLAUDE.md from potential-octo-garbanzo"
git push
cd ~/qxd-l3
git pull --rebase origin main
git push --set-upstream origin main
cd ~/qxd-l3 && git status && git log -n 2 --oneline
cd ~/qxd-l3 && gemini -m gemini-2.5-flash
cd ~/qxd-l3 && cat << 'EOF' > GEMINI.md
# QxD Layer L3 Workspace (`~/qxd-l3`)

## Context & Rules
- Project: QxD (QxD Node Grammar) Layer L3 state evaluation for `oeneyeOS`.
- Core grammar: Ternary phi-Trit values (`-`, `0`, `+`), `0;` fixpoint lock operator, and `S[...]S` state assertions (ignored when locked or invalid).
- Primary evaluator: `qxd_eval.py` (`TritState`, `eval_step`, `eval_qxd`, `run_file`, `--trace` CLI support).
- Sandbox tests: Keep test inputs in `sandbox/` (e.g., `sandbox/sample.qxd`) and leave core disk images such as `oeneyeOS.img` untouched.
- Never place third-party `@` handles on personal brand assets or files.
EOF

git add GEMINI.md && git commit -m "docs(qxd-l3): add GEMINI.md workspace instructions" && git push
~/improved-octo-adventure/BurpCheck $ cat summary.md
# TIER Software Integration Project - Summary.md
## ERP Suite - Employee Work Time Calculation
## BOM - Bill of Materials
### 1. Project Overview
- Project: BurpCheck / ERP Suite
- Repo: kaiolafketelhut/improved-octo-adventure
- Branch: main
- Purpose: Verify binary files with hexdiff + calculate employee work time
- Rules: 8.0h normal, 0.5h break if >6h, Overtime after 8h
### 2. BOM - Bill of Materials (Files)
| File | Type | Purpose |
| --- | --- | --- |
| Main.java | Java | MAIN.JAR hash checker |
| hexdiff.py | Python | Hexdiff + signature checks |
| erp_time.py | Python | ERP calc CSV + BIN |
| ERPTime.java | Java | ERP calc CSV |
| timesheet.csv | CSV | Test timesheet |
| timesheet.bin | BIN | Fingerprint machine test, 32-byte records |
| kdp.ximg | XIMG | Macintosh MIDI substitute, custom container |
| summary.md | Markdown | This file |
| BOM.csv | CSV | Bill of Materials for ERP import |
| .gitignore | Config | Ignore *.jar, *.class, bin/, obj/ |
### 3. Reference Checks - Test Files a.bin / b.bin
- Boot Sig 510-511 = 55 AA = Bootable sector signature. OK.
- Mac Type 0-3 = 4D 69 64 69 = ASCII 'Midi' = Macintosh File Type Code for MIDI.
- TIER ID 0x5254 = 'RT' = Custom TIER identification word at DS:DX via INT 48h.
- Diff at 0x0200 = File A has 0x52 ('R'), File B has 0x58 ('X').
### 4. Actual Check - kdp.ximg (Macintosh MIDI Substitute)
File: https://github.com/kaiolafketelhut/index.html/blob/main/kdp.ximg
Conclusion:
- kdp.ximg is a valid XIMG container, not a boot sector, not a raw MIDI file.
- It uses zlib compression (78 9C), so it must be decompressed before hexdiff.
- It is used as Macintosh MIDI substitute: we treat XIMG as the container.
### 5. ERP Results - Verified
Commit: ab19ed3 - ERP Suite: Employee work time calc CSV+BIN, 8h/0.5 break/OT, Java+Python
### 6. How To Use
### 7. Notes / Limitations
- INT 48h + 0x5254 is a custom TIER check, not a standard DOS interrupt.
- 0x55AA only applies to 512-byte boot sectors, not to 161-byte XIMG files.
- kdp.ximg last bytes check with xxd -s -2 fails on Termux (lseek error) - use tail -c 2 | xxd instead.
00000000: 5849 4d47 0101 7800 0000 1000 0000 789c XIMG..x.......x.
00000010: 1391 50f8 2f32 8a47 f128 1e92 f8fa ca76 ..P./2.G.(.....v
00000020: bcf8 0fcb 1ebc 78e5 f59f 78b1 a7f9 4cbc ......x...x...L.
00000030: 78eb e9a3 7871 4bcd 11bc 789f 931c 5e4c x...xqK...x...^L
00000040: 48bf c48b 1978 f139 233d bcf8 736f 325e H....x.9#=..so2^
00000050: 1caf d84f 1126 14be 56c7 a2f0 e2d1 f81d ...O.&..V.......
00000060: 8ddf d1f8 1d8d dfd1 f81d 8ddf d1f8 1d8d ................
00000070: dfd1 f81d 8ddf d1f8 1d8d dfd1 f81d 8ddf ................
00000080: d1f8 1d8d dfd1 f81d 8ddf d1f8 1d8d df81 ................
00000090: 8adf 811e ff1e c5a3 7814 938f 015d db59 ........x....].Y
File size: 161
Magic: b'XIMG'
Version: 1 1
zlib at 14: 789c
Decompressed size: 7680
First 32 decompressed: 141820ff141820ff141820ff141820ff141820ff141820ff141820ff141820ff
First 32 as text: b'\x14\x18 \xff\x14\x18 \xff\x14\x18 \xff\x14\x18 \xff\x14\x18 \xff\x14\x18 \xff\x14\x18 \xff\x14\x18 \xff'
https://github.com/kaiolafketelhut/index.html/blob/main/kdp.ximg
Boot Sig [510-511]: 55AA -> OK 0x55AA
Mac Type [0-3]: 4D696469 = 'Midi'
TIER ID 0x5254 ('RT'): FOUND at offset 512
0x0200 52 58 <-- DIFF
cd ~/qxd-l3 && cat << 'EOF' > GEMINI.md
# QxD Layer L3 Workspace (`~/qxd-l3`)

## Context & Rules
- Project: QxD (QxD Node Grammar) Layer L3 state evaluation for `oeneyeOS`.
- Core grammar: Ternary phi-Trit values (`-`, `0`, `+`), `0;` fixpoint lock operator, and `S[...]S` state assertions (ignored when locked or invalid).
- Primary evaluator: `qxd_eval.py` (`TritState`, `eval_step`, `eval_qxd`, `run_file`, `--trace` CLI support).
- Sandbox tests: Keep test inputs in `sandbox/` (e.g., `sandbox/sample.qxd`) and leave core disk images such as `oeneyeOS.img` untouched.
- Never place third-party `@` handles on personal brand assets or files.
EOF

git add GEMINI.md && git commit -m "docs(qxd-l3): add GEMINI.md workspace instructions" && git push
cd ~/qxd-l3
git push
cd ~/qxd-l3
rm -f "6h," NOT OK
git status
cd ~/qxd-l3
git pull --rebase origin main
git push
cd ~/qxd-l3 && git status && python3 qxd_eval.py --trace sandbox/sample.qxd
cd ~/qxd-l3 && gemini -m gemini-2.5-flash-lite
gemini
exit
gemini
