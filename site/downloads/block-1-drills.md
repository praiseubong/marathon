# Java Marathon: Block 1 micro-drills

301 drills. Write your answer before checking the key at the end. Every answer was produced by compiling and running the fragment (or a copy instrumented to count work) on JDK 21.

## Unit 03: Variables & assignment

### d001 · Predict the output

What does this print? Write every line before you check.

```java
int a = 3;
int b = a;
a = a + 4;
b = b * 2;
System.out.println(a);
System.out.println(b);
```

### d002 · Predict the output

What does this print? Write every line before you check.

```java
int a = 5;
int b = a;
a = a + 2;
b = b * 2;
System.out.println(a);
System.out.println(b);
```

### d003 · Predict the output

What does this print? Write every line before you check.

```java
int a = 7;
int b = a;
a = a + 10;
b = b * 2;
System.out.println(a);
System.out.println(b);
```

### d004 · Predict the output

What does this print? Write every line before you check.

```java
int a = 0;
int b = a;
a = a + 6;
b = b * 2;
System.out.println(a);
System.out.println(b);
```

### d005 · Predict the output

What does this print? Write every line before you check.

```java
int a = 12;
int b = a;
a = a + 1;
b = b * 2;
System.out.println(a);
System.out.println(b);
```

### d006 · Predict the output

What does this print? Write every line before you check.

```java
int x = 4;
int y = 9;
x = y;
y = x;
System.out.println(x);
System.out.println(y);
```

### d007 · Predict the output

What does this print? Write every line before you check.

```java
int x = 1;
int y = 2;
x = y;
y = x;
System.out.println(x);
System.out.println(y);
```

### d008 · Predict the output

What does this print? Write every line before you check.

```java
int x = 8;
int y = 3;
x = y;
y = x;
System.out.println(x);
System.out.println(y);
```

### d009 · Predict the output

What does this print? Write every line before you check.

```java
int total = 10;
total = total + (3);
total = total + (-5);
total = total + (2);
System.out.println(total);
```

### d010 · Predict the output

What does this print? Write every line before you check.

```java
int total = 0;
total = total + (7);
total = total + (7);
total = total + (-1);
System.out.println(total);
```

### d011 · Predict the output

What does this print? Write every line before you check.

```java
int total = 4;
total = total + (-4);
total = total + (10);
total = total + (1);
System.out.println(total);
```

## Unit 04: Arithmetic & integer division

### d012 · Predict the output

What does this print?

```java
System.out.println(17 / 5);
```

### d013 · Predict the output

What does this print?

```java
System.out.println(17 % 5);
```

### d014 · Predict the output

What does this print?

```java
System.out.println(5 / 2);
```

### d015 · Predict the output

What does this print?

```java
System.out.println(2 / 5);
```

### d016 · Predict the output

What does this print?

```java
System.out.println(20 % 4);
```

### d017 · Predict the output

What does this print?

```java
System.out.println(3 % 7);
```

### d018 · Predict the output

What does this print?

```java
System.out.println(2 + 3 * 4);
```

### d019 · Predict the output

What does this print?

```java
System.out.println((2 + 3) * 4);
```

### d020 · Predict the output

What does this print?

```java
System.out.println(10 - 4 - 3);
```

### d021 · Predict the output

What does this print?

```java
System.out.println(20 / 2 * 5);
```

### d022 · Predict the output

What does this print?

```java
System.out.println(20 / (2 * 5));
```

### d023 · Predict the output

What does this print?

```java
System.out.println(29 / 4 * 4);
```

### d024 · Predict the output

What does this print?

```java
System.out.println(29 - 29 / 4 * 4);
```

### d025 · Predict the output

What does this print?

```java
System.out.println((29 + 4 - 1) / 4);
```

### d026 · Predict the output

What does this print?

```java
System.out.println(7 + 8 / 2);
```

### d027 · Predict the output

What does this print?

```java
System.out.println((7 + 8) / 2);
```

### d028 · Predict the output

What does this print?

```java
System.out.println(100 % 10 + 100 / 10);
```

### d029 · Predict the output

What does this print?

```java
System.out.println(365 / 7);
```

### d030 · Predict the output

What does this print?

```java
System.out.println(365 % 7);
```

### d031 · Predict the output

What does this print?

```java
System.out.println(-7 / 2);
```

### d032 · Predict the output

What does this print? Write every line before you check.

```java
int beads = 29;
int perBracelet = 6;
System.out.println(beads / perBracelet);
System.out.println(beads % perBracelet);
```

### d033 · Predict the output

What does this print? Write every line before you check.

```java
int beads = 24;
int perBracelet = 6;
System.out.println(beads / perBracelet);
System.out.println(beads % perBracelet);
```

### d034 · Predict the output

What does this print? Write every line before you check.

```java
int beads = 5;
int perBracelet = 6;
System.out.println(beads / perBracelet);
System.out.println(beads % perBracelet);
```

### d035 · Predict the output

What does this print? Write every line before you check.

```java
int beads = 0;
int perBracelet = 6;
System.out.println(beads / perBracelet);
System.out.println(beads % perBracelet);
```

## Unit 05: Types & conversions

### d036 · Predict the output

What does this print? Write every line before you check.

```java
double average = 7 / 2;
System.out.println(average);
```

### d037 · Predict the output

What does this print? Write every line before you check.

```java
double average = (double) 7 / 2;
System.out.println(average);
```

### d038 · Predict the output

What does this print? Write every line before you check.

```java
double average = (double) (7 / 2);
System.out.println(average);
```

### d039 · Predict the output

What does this print? Write every line before you check.

```java
double average = 7.0 / 2;
System.out.println(average);
```

### d040 · Predict the output

What does this print? Write every line before you check.

```java
int whole = (int) 3.99;
System.out.println(whole);
```

### d041 · Predict the output

What does this print? Write every line before you check.

```java
int whole = (int) -3.99;
System.out.println(whole);
```

### d042 · Predict the output

What does this print? Write every line before you check.

```java
System.out.println(0.1 + 0.2);
```

### d043 · Predict the output

What does this print? Write every line before you check.

```java
System.out.println(0.1 + 0.2 == 0.3);
```

### d044 · Predict the output

What does this print? Write every line before you check.

```java
int big = 2147483647;
big = big + 1;
System.out.println(big);
```

### d045 · Predict the output

What does this print? Write every line before you check.

```java
int area = 50000 * 50000;
System.out.println(area);
```

### d046 · Predict the output

What does this print? Write every line before you check.

```java
long area = 50000 * 50000;
System.out.println(area);
```

### d047 · Predict the output

What does this print? Write every line before you check.

```java
long area = 50000L * 50000;
System.out.println(area);
```

## Unit 14: Nested loops & loop control

### d048 · Predict the output

What does this print? Write every line before you check.

```java
String text = "11";
int number = 11;
System.out.println(text + 1);
System.out.println(number + 1);
```

### d049 · Predict the output

What does this print? Write every line before you check.

```java
System.out.println(1 + 2 + "3");
System.out.println("1" + 2 + 3);
```

## Unit 07: Comparisons & booleans

### d050 · Predict the output

What does this print? Write every line before you check.

```java
int pages = 9;
boolean inRange = pages >= 10 && pages <= 20;
System.out.println(inRange);
System.out.println(!inRange);
```

### d051 · Predict the output

What does this print? Write every line before you check.

```java
int pages = 10;
boolean inRange = pages >= 10 && pages <= 20;
System.out.println(inRange);
System.out.println(!inRange);
```

### d052 · Predict the output

What does this print? Write every line before you check.

```java
int pages = 20;
boolean inRange = pages >= 10 && pages <= 20;
System.out.println(inRange);
System.out.println(!inRange);
```

### d053 · Predict the output

What does this print? Write every line before you check.

```java
int pages = 21;
boolean inRange = pages >= 10 && pages <= 20;
System.out.println(inRange);
System.out.println(!inRange);
```

### d054 · Predict the output

What does this print? Write every line before you check.

```java
int weight = 500;
String place = "local";
boolean accepted = weight <= 2000 && place.equals("local");
boolean flagged = weight > 2000 || place.equals("far");
System.out.println(accepted);
System.out.println(flagged);
```

### d055 · Predict the output

What does this print? Write every line before you check.

```java
int weight = 2500;
String place = "local";
boolean accepted = weight <= 2000 && place.equals("local");
boolean flagged = weight > 2000 || place.equals("far");
System.out.println(accepted);
System.out.println(flagged);
```

### d056 · Predict the output

What does this print? Write every line before you check.

```java
int weight = 500;
String place = "far";
boolean accepted = weight <= 2000 && place.equals("local");
boolean flagged = weight > 2000 || place.equals("far");
System.out.println(accepted);
System.out.println(flagged);
```

### d057 · Predict the output

What does this print? Write every line before you check.

```java
int sessions = 0;
boolean good = sessions > 0 && 30 / sessions >= 5;
System.out.println(good);
```

### d058 · Predict the output

What happens when this runs?

```java
int sessions = 0;
boolean good = 30 / sessions >= 5 && sessions > 0;
System.out.println(good);
```

### d059 · Predict the output

What does this print? Write every line before you check.

```java
int a = 5;
int b = 5;
System.out.println(a == b);
System.out.println(a != b);
System.out.println(a < b || a > b);
```

### d060 · Predict the output

What does this print? Write every line before you check.

```java
int a = 5;
int b = 6;
System.out.println(a == b);
System.out.println(a != b);
System.out.println(a < b || a > b);
```

## Unit 08: Decisions with if/else

### d061 · Predict the output

What does this print? Write every line before you check.

```java
int score = 80;
if (score >= 80) {
    System.out.println("A");
} else if (score >= 60) {
    System.out.println("B");
} else {
    System.out.println("C");
}
System.out.println("done");
```

### d062 · Predict the output

What does this print? Write every line before you check.

```java
int score = 79;
if (score >= 80) {
    System.out.println("A");
} else if (score >= 60) {
    System.out.println("B");
} else {
    System.out.println("C");
}
System.out.println("done");
```

### d063 · Predict the output

What does this print? Write every line before you check.

```java
int score = 60;
if (score >= 80) {
    System.out.println("A");
} else if (score >= 60) {
    System.out.println("B");
} else {
    System.out.println("C");
}
System.out.println("done");
```

### d064 · Predict the output

What does this print? Write every line before you check.

```java
int score = 59;
if (score >= 80) {
    System.out.println("A");
} else if (score >= 60) {
    System.out.println("B");
} else {
    System.out.println("C");
}
System.out.println("done");
```

### d065 · Predict the output

What does this print? Write every line before you check.

```java
int score = 100;
if (score >= 80) {
    System.out.println("A");
} else if (score >= 60) {
    System.out.println("B");
} else {
    System.out.println("C");
}
System.out.println("done");
```

### d066 · Predict the output

What does this print? Write every line before you check.

```java
int score = 85;
if (score >= 80) {
    System.out.println("A");
}
if (score >= 60) {
    System.out.println("B");
}
System.out.println("done");
```

### d067 · Predict the output

What does this print? Write every line before you check.

```java
int score = 65;
if (score >= 80) {
    System.out.println("A");
}
if (score >= 60) {
    System.out.println("B");
}
System.out.println("done");
```

### d068 · Predict the output

What does this print? Write every line before you check.

```java
int score = 40;
if (score >= 80) {
    System.out.println("A");
}
if (score >= 60) {
    System.out.println("B");
}
System.out.println("done");
```

### d069 · Predict the output

What does this print? Write every line before you check.

```java
int n = 3;
if (n > 5)
    System.out.println("big");
    System.out.println("checked");
```

### d070 · Predict the output

What does this print? Write every line before you check.

```java
int n = 8;
if (n > 5)
    System.out.println("big");
    System.out.println("checked");
```

### d071 · Predict the output

What does this print? Write every line before you check.

```java
int n = 3;
if (n > 5); {
    System.out.println("big");
}
```

### d072 · Predict the output

What does this print? Write every line before you check.

```java
int n = 8;
if (n > 5); {
    System.out.println("big");
}
```

## Unit 11: Repetition with while

### d073 · Predict the output

What does this print? Write every line before you check.

```java
int i = 0;
while (i < 3) {
    System.out.println(i);
    i = i + 1;
}
System.out.println("after the loop:");
System.out.println(i);
```

### d074 · Predict the output

What does this print? Write every line before you check.

```java
int i = 1;
while (i < 10) {
    System.out.println(i);
    i = i + 3;
}
System.out.println("after the loop:");
System.out.println(i);
```

### d075 · Predict the output

What does this print? Write every line before you check.

```java
int i = 5;
while (i < 5) {
    System.out.println(i);
    i = i + 1;
}
System.out.println("after the loop:");
System.out.println(i);
```

### d076 · Predict the output

What does this print? Write every line before you check.

```java
int i = 2;
while (i < 9) {
    System.out.println(i);
    i = i + 2;
}
System.out.println("after the loop:");
System.out.println(i);
```

### d077 · Predict the output

What does this print? Write every line before you check.

```java
int i = 10;
while (i < 4) {
    System.out.println(i);
    i = i + 1;
}
System.out.println("after the loop:");
System.out.println(i);
```

### d078 · Count the work

How many times does the body run, and how many times is the condition tested?

```java
int i = 0;
while (i <= 4) {
    i = i + 1;
}
```

### d079 · Count the work

How many times does the body run, and how many times is the condition tested?

```java
int i = 3;
while (i <= 3) {
    i = i + 1;
}
```

### d080 · Count the work

How many times does the body run, and how many times is the condition tested?

```java
int i = 1;
while (i <= 6) {
    i = i + 1;
}
```

### d081 · Predict the output

What does this print? Write every line before you check.

```java
int day = 1;
int total = 0;
while (day <= 3) {
    total = total + 10;
    day = day + 1;
}
System.out.println(total);
```

### d082 · Predict the output

What does this print? Write every line before you check.

```java
int day = 1;
int total = 0;
while (day <= 4) {
    total = total + 10;
    day = day + 1;
}
System.out.println(total);
```

## Unit 12: Counted loops with for

### d083 · Count the work

How many times does the body run?

```java
for (int i = 0; i < 5; i = i + 1) {
    // body
}
```

### d084 · Count the work

How many times does the body run?

```java
for (int i = 0; i <= 5; i = i + 1) {
    // body
}
```

### d085 · Count the work

How many times does the body run?

```java
for (int i = 1; i <= 5; i = i + 1) {
    // body
}
```

### d086 · Count the work

How many times does the body run?

```java
for (int i = 1; i < 5; i = i + 1) {
    // body
}
```

### d087 · Count the work

How many times does the body run?

```java
for (int i = 5; i > 0; i = i - 1) {
    // body
}
```

### d088 · Count the work

How many times does the body run?

```java
for (int i = 0; i < 5; i = i + 2) {
    // body
}
```

### d089 · Count the work

How many times does the body run?

```java
for (int i = 5; i < 3; i = i + 1) {
    // body
}
```

### d090 · Count the work

How many times does the body run?

```java
for (int i = 0; i < 8; i = i + 1) {
    // body
}
```

### d091 · Count the work

How many times does the body run?

```java
for (int i = 0; i <= 8; i = i + 1) {
    // body
}
```

### d092 · Count the work

How many times does the body run?

```java
for (int i = 1; i <= 8; i = i + 1) {
    // body
}
```

### d093 · Count the work

How many times does the body run?

```java
for (int i = 1; i < 8; i = i + 1) {
    // body
}
```

### d094 · Count the work

How many times does the body run?

```java
for (int i = 8; i > 0; i = i - 1) {
    // body
}
```

### d095 · Count the work

How many times does the body run?

```java
for (int i = 0; i < 8; i = i + 2) {
    // body
}
```

### d096 · Count the work

How many times does the body run?

```java
for (int i = 8; i < 3; i = i + 1) {
    // body
}
```

### d097 · Predict the output

What does this print? Write every line before you check.

```java
int total = 0;
for (int week = 1; week <= 4; week = week + 1) {
    total = total + week;
    System.out.println(total);
}
System.out.println("final total:");
System.out.println(total);
```

### d098 · Predict the output

What does this print? Write every line before you check.

```java
int total = 0;
for (int week = 1; week <= 1; week = week + 1) {
    total = total + week;
    System.out.println(total);
}
System.out.println("final total:");
System.out.println(total);
```

### d099 · Predict the output

What does this print? Write every line before you check.

```java
int total = 0;
for (int week = 1; week <= 0; week = week + 1) {
    total = total + week;
    System.out.println(total);
}
System.out.println("final total:");
System.out.println(total);
```

## Unit 13: Input loops & do/while

### d100 · Predict the output

What does this print? Write every line before you check.

```java
int n = 3;
do {
    System.out.println(n);
    n = n - 1;
} while (n > 0);
```

### d101 · Predict the output

What does this print? Write every line before you check.

```java
int n = 3;
while (n > 0) {
    System.out.println(n);
    n = n - 1;
}
```

### d102 · Predict the output

What does this print? Write every line before you check.

```java
int n = 0;
do {
    System.out.println(n);
    n = n - 1;
} while (n > 0);
```

### d103 · Predict the output

What does this print? Write every line before you check.

```java
int n = 0;
while (n > 0) {
    System.out.println(n);
    n = n - 1;
}
```

### d104 · Predict the output

What does this print? Write every line before you check.

```java
int n = 5;
do {
    System.out.println(n);
    n = n - 1;
} while (n > 4);
```

### d105 · Predict the output

What does this print? Write every line before you check.

```java
int n = 5;
while (n > 4) {
    System.out.println(n);
    n = n - 1;
}
```

## Unit 14: Nested loops & loop control

### d106 · Count the work

How many times does the inner body run?

```java
for (int r = 0; r < 3; r = r + 1) {
    for (int c = 0; c < 4; c = c + 1) {
        // body
    }
}
```

### d107 · Count the work

How many times does the inner body run?

```java
for (int r = 0; r < 2; r = r + 1) {
    for (int c = 0; c < 5; c = c + 1) {
        // body
    }
}
```

### d108 · Count the work

How many times does the inner body run?

```java
for (int r = 0; r < 0; r = r + 1) {
    for (int c = 0; c < 4; c = c + 1) {
        // body
    }
}
```

### d109 · Count the work

How many times does the inner body run?

```java
for (int r = 0; r < 4; r = r + 1) {
    for (int c = 0; c < 0; c = c + 1) {
        // body
    }
}
```

### d110 · Count the work

How many times does the inner body run?

```java
for (int r = 0; r < 4; r = r + 1) {
    for (int c = 0; c < r; c = c + 1) {
        // body
    }
}
```

### d111 · Count the work

How many times does the inner body run?

```java
for (int r = 0; r < 6; r = r + 1) {
    for (int c = 0; c < r; c = c + 1) {
        // body
    }
}
```

### d112 · Predict the output

What does this print? Write every line before you check.

```java
for (int r = 1; r <= 3; r = r + 1) {
    for (int c = 1; c <= r; c = c + 1) {
        System.out.print("*");
    }
    System.out.println();
}
```

### d113 · Predict the output

What does this print? Write every line before you check.

```java
for (int r = 1; r <= 2; r = r + 1) {
    for (int c = 1; c <= r; c = c + 1) {
        System.out.print("*");
    }
    System.out.println();
}
```

### d114 · Predict the output

What does this print? Write every line before you check.

```java
for (int seat = 1; seat <= 5; seat = seat + 1) {
    if (seat == 3) {
        continue;
    }
    System.out.println(seat);
}
```

### d115 · Predict the output

What does this print? Write every line before you check.

```java
for (int seat = 1; seat <= 5; seat = seat + 1) {
    if (seat == 3) {
        break;
    }
    System.out.println(seat);
}
System.out.println("end");
```

### d116 · Predict the output

What does this print? Write every line before you check.

```java
for (int row = 1; row <= 2; row = row + 1) {
    for (int seat = 1; seat <= 3; seat = seat + 1) {
        if (seat == 2) {
            break;
        }
        System.out.println(row + "-" + seat);
    }
}
```

## Unit 19: Updates, ++ and switch

### d117 · Predict the output

What does this print? Write every line before you check.

```java
int a = 5;
int b = a++;
System.out.println(a);
System.out.println(b);
```

### d118 · Predict the output

What does this print? Write every line before you check.

```java
int a = 5;
int b = ++a;
System.out.println(a);
System.out.println(b);
```

### d119 · Predict the output

What does this print? Write every line before you check.

```java
int x = 7;
x += 3;
x *= 2;
System.out.println(x);
```

### d120 · Predict the output

What does this print? Write every line before you check.

```java
int x = 7;
x /= 2;
System.out.println(x);
```

### d121 · Predict the output

What does this print? Write every line before you check.

```java
int x = 10;
x -= 3 + 2;
System.out.println(x);
```

### d122 · Predict the output

What does this print? Write every line before you check.

```java
int count = 3;
count--;
count--;
System.out.println(count);
```

### d123 · Predict the output

What does this print? Write every line before you check.

```java
int seats = 0;
String label = seats > 0 ? "open" : "full";
System.out.println(label);
```

### d124 · Predict the output

What does this print? Write every line before you check.

```java
int day = 1;
switch (day) {
    case 1:
        System.out.println("one");
    case 2:
        System.out.println("two");
        break;
    case 3:
        System.out.println("three");
    default:
        System.out.println("other");
}
```

### d125 · Predict the output

What does this print? Write every line before you check.

```java
int day = 2;
switch (day) {
    case 1:
        System.out.println("one");
    case 2:
        System.out.println("two");
        break;
    case 3:
        System.out.println("three");
    default:
        System.out.println("other");
}
```

### d126 · Predict the output

What does this print? Write every line before you check.

```java
int day = 3;
switch (day) {
    case 1:
        System.out.println("one");
    case 2:
        System.out.println("two");
        break;
    case 3:
        System.out.println("three");
    default:
        System.out.println("other");
}
```

### d127 · Predict the output

What does this print? Write every line before you check.

```java
int day = 4;
switch (day) {
    case 1:
        System.out.println("one");
    case 2:
        System.out.println("two");
        break;
    case 3:
        System.out.println("three");
    default:
        System.out.println("other");
}
```

### d128 · Predict the output

What does this print? Write every line before you check.

```java
int day = 2;
String kind = switch (day) {
    case 6, 7 -> "weekend";
    default -> "weekday";
};
System.out.println(kind);
```

### d129 · Predict the output

What does this print? Write every line before you check.

```java
int day = 6;
String kind = switch (day) {
    case 6, 7 -> "weekend";
    default -> "weekday";
};
System.out.println(kind);
```

### d130 · Count the work

How many times does the body run?

```java
for (int i = 1; i <= 10; i++) {
    // body
}
```

### d131 · Count the work

How many times does the body run?

```java
for (int i = 4; i <= 10; i++) {
    // body
}
```

## Unit 20: Primitives, chars & bits

### d132 · Predict the output

What does this print? Write every line before you check.

```java
char c = 'A';
int code = c + 1;
System.out.println(code);
```

### d133 · Predict the output

What does this print? Write every line before you check.

```java
char c = 'A';
System.out.println((char) (c + 1));
```

### d134 · Predict the output

What does this print? Write every line before you check.

```java
char digit = '7';
System.out.println(digit - '0');
```

### d135 · Predict the output

What does this print? Write every line before you check.

```java
System.out.println(6 & 3);
```

### d136 · Predict the output

What does this print? Write every line before you check.

```java
System.out.println(6 | 3);
```

### d137 · Predict the output

What does this print? Write every line before you check.

```java
System.out.println(6 ^ 3);
```

### d138 · Predict the output

What does this print? Write every line before you check.

```java
System.out.println(1 << 4);
```

### d139 · Predict the output

What does this print? Write every line before you check.

```java
System.out.println(40 >> 2);
```

### d140 · Predict the output

What does this print? Write every line before you check.

```java
long big = 3_000_000_000L;
System.out.println(big);
```

## Unit 21: Algorithm traces

### d141 · Predict the output

What does this print? Write every line before you check.

```java
int n = 4096;
int sum = 0;
while (n > 0) {
    sum = sum + n % 10;
    n = n / 10;
}
System.out.println(sum);
```

### d142 · Predict the output

What does this print? Write every line before you check.

```java
int n = 907;
int sum = 0;
while (n > 0) {
    sum = sum + n % 10;
    n = n / 10;
}
System.out.println(sum);
```

### d143 · Predict the output

What does this print? Write every line before you check.

```java
int n = 0;
int sum = 0;
while (n > 0) {
    sum = sum + n % 10;
    n = n / 10;
}
System.out.println(sum);
```

### d144 · Predict the output

What does this print? Write every line before you check.

```java
int a = 48;
int b = 18;
while (b != 0) {
    int r = a % b;
    a = b;
    b = r;
    System.out.println(a + " " + b);
}
System.out.println("gcd " + a);
```

### d145 · Predict the output

What does this print? Write every line before you check.

```java
int a = 17;
int b = 5;
while (b != 0) {
    int r = a % b;
    a = b;
    b = r;
    System.out.println(a + " " + b);
}
System.out.println("gcd " + a);
```

### d146 · Predict the output

What does this print? Write every line before you check.

```java
int a = 12;
int b = 12;
while (b != 0) {
    int r = a % b;
    a = b;
    b = r;
    System.out.println(a + " " + b);
}
System.out.println("gcd " + a);
```

### d147 · Predict the output

What does this print? Write every line before you check.

```java
int n = 6;
int count = 0;
for (int d = 1; d <= n; d++) {
    if (n % d == 0) {
        count++;
    }
}
System.out.println(count);
```

### d148 · Predict the output

What does this print? Write every line before you check.

```java
int n = 7;
int count = 0;
for (int d = 1; d <= n; d++) {
    if (n % d == 0) {
        count++;
    }
}
System.out.println(count);
```

### d149 · Predict the output

What does this print? Write every line before you check.

```java
long product = 1;
for (int k = 2; k <= 4; k++) {
    product = product * k;
}
System.out.println(product);
```

### d150 · Predict the output

What does this print? Write every line before you check.

```java
long product = 1;
for (int k = 2; k <= 1; k++) {
    product = product * k;
}
System.out.println(product);
```

## Unit 12: Counted loops with for

### d151 · Find the off-by-one

Requirement: Print the numbers 1 to 5. What does this code actually print, and what is the smallest fix?

```java
for (int i = 1; i < 5; i = i + 1) {
    System.out.println(i);
}
```

### d152 · Find the off-by-one

Requirement: Print exactly 3 lines of "-". What does this code actually print, and what is the smallest fix?

```java
for (int i = 0; i <= 3; i = i + 1) {
    System.out.println("-");
}
```

### d153 · Find the off-by-one

Requirement: Print the countdown 3, 2, 1. What does this code actually print, and what is the smallest fix?

```java
for (int i = 3; i >= 0; i = i - 1) {
    System.out.println(i);
}
```

## Unit 11: Repetition with while

### d154 · Find the off-by-one

Requirement: Add the days 1 through 4 (should be 10). What does this code actually print, and what is the smallest fix?

```java
int day = 1;
int total = 0;
while (day < 4) {
    total = total + day;
    day = day + 1;
}
System.out.println(total);
```

### d155 · Find the off-by-one

Requirement: Count down from 3 and print "Go" once at the end. What does this code actually print, and what is the smallest fix?

```java
int n = 3;
while (n >= 0) {
    System.out.println(n);
    n = n - 1;
}
System.out.println("Go");
```

## Unit 12: Counted loops with for

### d156 · Find the off-by-one

Requirement: Print the even numbers from 2 to 10. What does this code actually print, and what is the smallest fix?

```java
for (int i = 2; i < 10; i = i + 2) {
    System.out.println(i);
}
```

## Unit 14: Nested loops & loop control

### d157 · Find the off-by-one

Requirement: Print a 2-row by 3-seat grid of "#", one row per line. What does this code actually print, and what is the smallest fix?

```java
for (int r = 0; r < 2; r = r + 1) {
    for (int s = 0; s <= 3; s = s + 1) {
        System.out.print("#");
    }
    System.out.println();
}
```

## Unit 21: Algorithm traces

### d158 · Find the off-by-one

Requirement: Sum the numbers 1 to n for n = 5 (should be 15). What does this code actually print, and what is the smallest fix?

```java
int n = 5;
int sum = 0;
for (int k = 0; k < n; k++) {
    sum = sum + k;
}
System.out.println(sum);
```

## Unit 11: Repetition with while

### d159 · Find the off-by-one

Requirement: Read until the counter reaches 3 attempts (3 lines). What does this code actually print, and what is the smallest fix?

```java
int attempts = 0;
while (attempts <= 3) {
    System.out.println(attempts);
    attempts = attempts + 1;
}
```

## Unit 14: Nested loops & loop control

### d160 · Find the off-by-one

Requirement: Print a triangle of 3 rows: *, **, ***. What does this code actually print, and what is the smallest fix?

```java
for (int r = 1; r <= 3; r = r + 1) {
    for (int c = 1; c < r; c = c + 1) {
        System.out.print("*");
    }
    System.out.println();
}
```

## Unit 03: Variables & assignment

### d161 · Predict the output

What does this print? Write every line before you check.

```java
int a = 2;
int b = 9;
a = a + b;
b = a - b;
a = a - b;
System.out.println(a);
System.out.println(b);
```

### d162 · Predict the output

What does this print? Write every line before you check.

```java
int a = 6;
int b = 6;
a = a + b;
b = a - b;
a = a - b;
System.out.println(a);
System.out.println(b);
```

### d163 · Predict the output

What does this print? Write every line before you check.

```java
int a = 10;
int b = 1;
a = a + b;
b = a - b;
a = a - b;
System.out.println(a);
System.out.println(b);
```

### d164 · Predict the output

What does this print? Write every line before you check.

```java
int a = 0;
int b = 4;
a = a + b;
b = a - b;
a = a - b;
System.out.println(a);
System.out.println(b);
```

### d165 · Predict the output

What does this print? Write every line before you check.

```java
int a = 15;
int b = 5;
a = a + b;
b = a - b;
a = a - b;
System.out.println(a);
System.out.println(b);
```

### d166 · Predict the output

What does this print? Write every line before you check.

```java
int x = 1;
int y = 2;
int z = 3;
int keep = x;
x = y;
y = z;
z = keep;
System.out.println(x);
System.out.println(y);
System.out.println(z);
```

### d167 · Predict the output

What does this print? Write every line before you check.

```java
int x = 7;
int y = 0;
int z = 4;
int keep = x;
x = y;
y = z;
z = keep;
System.out.println(x);
System.out.println(y);
System.out.println(z);
```

### d168 · Predict the output

What does this print? Write every line before you check.

```java
int x = 5;
int y = 5;
int z = 9;
int keep = x;
x = y;
y = z;
z = keep;
System.out.println(x);
System.out.println(y);
System.out.println(z);
```

### d169 · Predict the output

What does this print? Write every line before you check.

```java
int score = 5;
score = score * 2;
score = score - 1;
score = score * score;
System.out.println(score);
```

### d170 · Predict the output

What does this print? Write every line before you check.

```java
int score = 0;
score = score * 2;
score = score - 1;
score = score * score;
System.out.println(score);
```

### d171 · Predict the output

What does this print? Write every line before you check.

```java
int score = -3;
score = score * 2;
score = score - 1;
score = score * score;
System.out.println(score);
```

## Unit 04: Arithmetic & integer division

### d172 · Predict the output

What does this print?

```java
System.out.println(14 % 2);
```

### d173 · Predict the output

What does this print?

```java
System.out.println(15 % 2);
```

### d174 · Predict the output

What does this print?

```java
System.out.println(4096 % 10);
```

### d175 · Predict the output

What does this print?

```java
System.out.println(4096 / 10);
```

### d176 · Predict the output

What does this print?

```java
System.out.println(4096 / 100 % 10);
```

### d177 · Predict the output

What does this print?

```java
System.out.println(3725 / 60);
```

### d178 · Predict the output

What does this print?

```java
System.out.println(3725 % 60);
```

### d179 · Predict the output

What does this print?

```java
System.out.println(100 / 7 * 7 + 100 % 7);
```

### d180 · Predict the output

What does this print?

```java
System.out.println(1 + 2 * 3 - 4 / 2);
```

### d181 · Predict the output

What does this print?

```java
System.out.println((1 + 2) * (3 - 4) / 2);
```

### d182 · Predict the output

What does this print?

```java
System.out.println(8 / 3 + 8 % 3);
```

### d183 · Predict the output

What does this print?

```java
System.out.println(0 % 5);
```

### d184 · Predict the output

What does this print?

```java
System.out.println(17 % 1);
```

### d185 · Predict the output

What does this print?

```java
System.out.println(2 * 3 % 4);
```

### d186 · Predict the output

What does this print?

```java
System.out.println(2 * (3 % 4));
```

### d187 · Predict the output

What does this print? Write every line before you check.

```java
int seats = 26;
int perRow = 4;
int fullRows = seats / perRow;
int extra = seats % perRow;
int rowsNeeded = (seats + perRow - 1) / perRow;
System.out.println(fullRows);
System.out.println(extra);
System.out.println(rowsNeeded);
```

### d188 · Predict the output

What does this print? Write every line before you check.

```java
int seats = 30;
int perRow = 6;
int fullRows = seats / perRow;
int extra = seats % perRow;
int rowsNeeded = (seats + perRow - 1) / perRow;
System.out.println(fullRows);
System.out.println(extra);
System.out.println(rowsNeeded);
```

### d189 · Predict the output

What does this print? Write every line before you check.

```java
int seats = 3;
int perRow = 10;
int fullRows = seats / perRow;
int extra = seats % perRow;
int rowsNeeded = (seats + perRow - 1) / perRow;
System.out.println(fullRows);
System.out.println(extra);
System.out.println(rowsNeeded);
```

## Unit 05: Types & conversions

### d190 · Predict the output

What does this print? Write every line before you check.

```java
int whole = 5;
double wide = whole;
System.out.println(wide);
```

### d191 · Predict the output

What does this print? Write every line before you check.

```java
double price = 0.29;
int cents = (int) (price * 100);
System.out.println(cents);
```

### d192 · Predict the output

What does this print? Write every line before you check.

```java
int total = 10;
int count = 4;
double average = total / count;
System.out.println(average);
```

### d193 · Predict the output

What does this print? Write every line before you check.

```java
int total = 10;
int count = 4;
double average = (double) total / count;
System.out.println(average);
```

### d194 · Predict the output

What does this print? Write every line before you check.

```java
double d = 7.9;
int i = (int) d;
double back = i;
System.out.println(back);
```

### d195 · Predict the output

What does this print? Write every line before you check.

```java
long big = 3_000_000_000L;
int small = (int) big;
System.out.println(small);
```

### d196 · Predict the output

What does this print? Write every line before you check.

```java
int min = -2147483648;
min = min - 1;
System.out.println(min);
```

### d197 · Predict the output

What does this print? Write every line before you check.

```java
System.out.println(1.0 / 3 * 3);
```

### d198 · Predict the output

What does this print? Write every line before you check.

```java
System.out.println(0.1 * 3);
```

### d199 · Predict the output

What does this print? Write every line before you check.

```java
System.out.println(10 / 4 * 1.0);
```

## Unit 07: Comparisons & booleans

### d200 · Predict the output

What does this print? Write every line before you check.

```java
int temp = -5;
boolean comfortable = temp >= 18 && temp <= 35;
boolean extreme = temp < 0 || temp > 35;
System.out.println(comfortable);
System.out.println(extreme);
```

### d201 · Predict the output

What does this print? Write every line before you check.

```java
int temp = 0;
boolean comfortable = temp >= 18 && temp <= 35;
boolean extreme = temp < 0 || temp > 35;
System.out.println(comfortable);
System.out.println(extreme);
```

### d202 · Predict the output

What does this print? Write every line before you check.

```java
int temp = 18;
boolean comfortable = temp >= 18 && temp <= 35;
boolean extreme = temp < 0 || temp > 35;
System.out.println(comfortable);
System.out.println(extreme);
```

### d203 · Predict the output

What does this print? Write every line before you check.

```java
int temp = 35;
boolean comfortable = temp >= 18 && temp <= 35;
boolean extreme = temp < 0 || temp > 35;
System.out.println(comfortable);
System.out.println(extreme);
```

### d204 · Predict the output

What does this print? Write every line before you check.

```java
int temp = 36;
boolean comfortable = temp >= 18 && temp <= 35;
boolean extreme = temp < 0 || temp > 35;
System.out.println(comfortable);
System.out.println(extreme);
```

### d205 · Predict the output

What does this print? Write every line before you check.

```java
boolean a = true;
boolean b = true;
System.out.println(!(a && b));
System.out.println(!a || !b);
System.out.println(!(a || b));
System.out.println(!a && !b);
```

### d206 · Predict the output

What does this print? Write every line before you check.

```java
boolean a = true;
boolean b = false;
System.out.println(!(a && b));
System.out.println(!a || !b);
System.out.println(!(a || b));
System.out.println(!a && !b);
```

### d207 · Predict the output

What does this print? Write every line before you check.

```java
boolean a = false;
boolean b = false;
System.out.println(!(a && b));
System.out.println(!a || !b);
System.out.println(!(a || b));
System.out.println(!a && !b);
```

### d208 · Predict the output

What does this print? Write every line before you check.

```java
int n = 4;
boolean even = n % 2 == 0;
boolean small = n < 5;
System.out.println(even && small);
System.out.println(even || small);
System.out.println(even != small);
```

### d209 · Predict the output

What does this print? Write every line before you check.

```java
int n = 7;
boolean even = n % 2 == 0;
boolean small = n < 5;
System.out.println(even && small);
System.out.println(even || small);
System.out.println(even != small);
```

## Unit 08: Decisions with if/else

### d210 · Predict the output

What does this print? Write every line before you check.

```java
int x = 5;
int y = 5;
if (x > 0) {
    if (y > 0) {
        System.out.println("both positive");
    } else {
        System.out.println("only x");
    }
} else if (y > 0) {
    System.out.println("only y");
} else {
    System.out.println("neither");
}
```

### d211 · Predict the output

What does this print? Write every line before you check.

```java
int x = 5;
int y = -1;
if (x > 0) {
    if (y > 0) {
        System.out.println("both positive");
    } else {
        System.out.println("only x");
    }
} else if (y > 0) {
    System.out.println("only y");
} else {
    System.out.println("neither");
}
```

### d212 · Predict the output

What does this print? Write every line before you check.

```java
int x = -2;
int y = 3;
if (x > 0) {
    if (y > 0) {
        System.out.println("both positive");
    } else {
        System.out.println("only x");
    }
} else if (y > 0) {
    System.out.println("only y");
} else {
    System.out.println("neither");
}
```

### d213 · Predict the output

What does this print? Write every line before you check.

```java
int x = -2;
int y = -3;
if (x > 0) {
    if (y > 0) {
        System.out.println("both positive");
    } else {
        System.out.println("only x");
    }
} else if (y > 0) {
    System.out.println("only y");
} else {
    System.out.println("neither");
}
```

### d214 · Predict the output

What does this print? Write every line before you check.

```java
int x = 5;
int y = -1;
if (x > 0)
    if (y > 0)
        System.out.println("A");
else
    System.out.println("B");
System.out.println("end");
```

### d215 · Predict the output

What does this print? Write every line before you check.

```java
int x = -5;
int y = -1;
if (x > 0)
    if (y > 0)
        System.out.println("A");
else
    System.out.println("B");
System.out.println("end");
```

### d216 · Predict the output

What does this print? Write every line before you check.

```java
int age = 12;
String group;
if (age < 13) {
    group = "child";
} else if (age <= 19) {
    group = "teen";
} else {
    group = "adult";
}
System.out.println(group);
```

### d217 · Predict the output

What does this print? Write every line before you check.

```java
int age = 13;
String group;
if (age < 13) {
    group = "child";
} else if (age <= 19) {
    group = "teen";
} else {
    group = "adult";
}
System.out.println(group);
```

### d218 · Predict the output

What does this print? Write every line before you check.

```java
int age = 19;
String group;
if (age < 13) {
    group = "child";
} else if (age <= 19) {
    group = "teen";
} else {
    group = "adult";
}
System.out.println(group);
```

### d219 · Predict the output

What does this print? Write every line before you check.

```java
int age = 20;
String group;
if (age < 13) {
    group = "child";
} else if (age <= 19) {
    group = "teen";
} else {
    group = "adult";
}
System.out.println(group);
```

## Unit 11: Repetition with while

### d220 · Predict the output

What does this print? Write every line before you check.

```java
int n = 10;
int steps = 0;
while (n > 1) {
    n = n / 2;
    steps = steps + 1;
}
System.out.println(steps);
```

### d221 · Predict the output

What does this print? Write every line before you check.

```java
int n = 7;
int steps = 0;
while (n > 1) {
    n = n / 2;
    steps = steps + 1;
}
System.out.println(steps);
```

### d222 · Predict the output

What does this print? Write every line before you check.

```java
int n = 1;
int steps = 0;
while (n > 1) {
    n = n / 2;
    steps = steps + 1;
}
System.out.println(steps);
```

### d223 · Predict the output

What does this print? Write every line before you check.

```java
int total = 0;
int next = 1;
while (total < 10) {
    total = total + next;
    next = next + 1;
}
System.out.println(total);
System.out.println(next);
```

### d224 · Predict the output

What does this print? Write every line before you check.

```java
int total = 0;
int next = 1;
while (total < 1) {
    total = total + next;
    next = next + 1;
}
System.out.println(total);
System.out.println(next);
```

### d225 · Predict the output

What does this print? Write every line before you check.

```java
int total = 0;
int next = 1;
while (total < 0) {
    total = total + next;
    next = next + 1;
}
System.out.println(total);
System.out.println(next);
```

### d226 · Predict the output

What does this print? Write every line before you check.

```java
int left = 20;
while (left > 0) {
    System.out.println(left);
    left = left - 3;
}
```

### d227 · Predict the output

What does this print? Write every line before you check.

```java
int left = 9;
while (left > 0) {
    System.out.println(left);
    left = left - 9;
}
```

## Unit 12: Counted loops with for

### d228 · Count the work

How many times does the body run?

```java
for (int i = 0; i < 3; i = i + 1) {
    // body
}
```

### d229 · Count the work

How many times does the body run?

```java
for (int i = 0; i <= 3; i = i + 1) {
    // body
}
```

### d230 · Count the work

How many times does the body run?

```java
for (int i = 1; i <= 3; i = i + 1) {
    // body
}
```

### d231 · Count the work

How many times does the body run?

```java
for (int i = 1; i < 3; i = i + 1) {
    // body
}
```

### d232 · Count the work

How many times does the body run?

```java
for (int i = 3; i > 0; i = i - 1) {
    // body
}
```

### d233 · Count the work

How many times does the body run?

```java
for (int i = 0; i < 3; i = i + 2) {
    // body
}
```

### d234 · Count the work

How many times does the body run?

```java
for (int i = 3; i < 3; i = i + 1) {
    // body
}
```

### d235 · Count the work

How many times does the body run?

```java
for (int i = 0; i < 10; i = i + 1) {
    // body
}
```

### d236 · Count the work

How many times does the body run?

```java
for (int i = 0; i <= 10; i = i + 1) {
    // body
}
```

### d237 · Count the work

How many times does the body run?

```java
for (int i = 1; i <= 10; i = i + 1) {
    // body
}
```

### d238 · Count the work

How many times does the body run?

```java
for (int i = 1; i < 10; i = i + 1) {
    // body
}
```

### d239 · Count the work

How many times does the body run?

```java
for (int i = 10; i > 0; i = i - 1) {
    // body
}
```

### d240 · Count the work

How many times does the body run?

```java
for (int i = 0; i < 10; i = i + 2) {
    // body
}
```

### d241 · Count the work

How many times does the body run?

```java
for (int i = 10; i < 3; i = i + 1) {
    // body
}
```

### d242 · Predict the output

What does this print? Write every line before you check.

```java
int product = 1;
for (int k = 1; k <= 5; k = k + 1) {
    product = product * 2;
}
System.out.println(product);
```

### d243 · Predict the output

What does this print? Write every line before you check.

```java
for (int k = 5; k >= 1; k = k - 1) {
    System.out.println(k * k);
}
```

### d244 · Predict the output

What does this print? Write every line before you check.

```java
int product = 1;
for (int k = 1; k <= 3; k = k + 1) {
    product = product * 2;
}
System.out.println(product);
```

### d245 · Predict the output

What does this print? Write every line before you check.

```java
for (int k = 3; k >= 1; k = k - 1) {
    System.out.println(k * k);
}
```

## Unit 13: Input loops & do/while

### d246 · Predict the output

What does this print? Write every line before you check.

```java
int value = 0;
int count = 0;
while (value != 0) {
    count = count + 1;
    value = value - 1;
}
System.out.println(count);
```

### d247 · Predict the output

What does this print? Write every line before you check.

```java
int value = 0;
int count = 0;
do {
    count = count + 1;
    value = value - 1;
} while (value > 0);
System.out.println(count);
```

### d248 · Predict the output

What does this print? Write every line before you check.

```java
int value = 4;
int count = 0;
while (value != 0) {
    count = count + 1;
    value = value - 1;
}
System.out.println(count);
```

### d249 · Predict the output

What does this print? Write every line before you check.

```java
int value = 4;
int count = 0;
do {
    count = count + 1;
    value = value - 1;
} while (value > 0);
System.out.println(count);
```

## Unit 14: Nested loops & loop control

### d250 · Count the work

How many times does the inner body run?

```java
for (int r = 0; r < 3; r = r + 1) {
    for (int c = 0; c <= r; c = c + 1) {
        // body
    }
}
```

### d251 · Count the work

How many times does the inner body run?

```java
for (int r = 0; r < 3; r = r + 1) {
    for (int c = 0; c < 3; c = c + 1) {
        // body
    }
}
```

### d252 · Count the work

How many times does the inner body run?

```java
for (int r = 0; r < 3; r = r + 1) {
    for (int c = r; c < 3; c = c + 1) {
        // body
    }
}
```

### d253 · Count the work

How many times does the inner body run?

```java
for (int r = 0; r < 4; r = r + 1) {
    for (int c = 0; c <= r; c = c + 1) {
        // body
    }
}
```

### d254 · Count the work

How many times does the inner body run?

```java
for (int r = 0; r < 4; r = r + 1) {
    for (int c = 0; c < 4; c = c + 1) {
        // body
    }
}
```

### d255 · Count the work

How many times does the inner body run?

```java
for (int r = 0; r < 4; r = r + 1) {
    for (int c = r; c < 4; c = c + 1) {
        // body
    }
}
```

### d256 · Predict the output

What does this print? Write every line before you check.

```java
for (int r = 1; r <= 3; r = r + 1) {
    String line = "";
    for (int c = 1; c <= r; c = c + 1) {
        line = line + c;
    }
    System.out.println(line);
}
```

### d257 · Predict the output

What does this print? Write every line before you check.

```java
for (int r = 1; r <= 2; r = r + 1) {
    String line = "";
    for (int c = 1; c <= r; c = c + 1) {
        line = line + c;
    }
    System.out.println(line);
}
```

### d258 · Predict the output

What does this print? Write every line before you check.

```java
int total = 0;
for (int k = 1; k <= 5; k = k + 1) {
    if (k % 2 == 0) {
        continue;
    }
    total = total + k;
}
System.out.println(total);
```

### d259 · Predict the output

What does this print? Write every line before you check.

```java
int total = 0;
for (int k = 1; k <= 5; k = k + 1) {
    if (k % 4 == 0) {
        continue;
    }
    total = total + k;
}
System.out.println(total);
```

### d260 · Predict the output

What does this print? Write every line before you check.

```java
int found = -1;
for (int k = 1; k <= 10; k = k + 1) {
    if (k * k > 20) {
        found = k;
        break;
    }
}
System.out.println(found);
```

## Unit 19: Updates, ++ and switch

### d261 · Predict the output

What does this print? Write every line before you check.

```java
int i = 3;
int j = i++ + i;
System.out.println(j);
```

### d262 · Predict the output

What does this print? Write every line before you check.

```java
int i = 3;
int j = ++i + i;
System.out.println(j);
```

### d263 · Predict the output

What does this print? Write every line before you check.

```java
int x = 5;
x *= 2 + 3;
System.out.println(x);
```

### d264 · Predict the output

What does this print? Write every line before you check.

```java
int x = 17;
x %= 5;
System.out.println(x);
```

### d265 · Predict the output

What does this print? Write every line before you check.

```java
int count = 0;
for (int k = 0; k < 4; k++) {
    count += k;
}
System.out.println(count);
```

### d266 · Predict the output

What does this print? Write every line before you check.

```java
int a = 4;
int b = 9;
int larger = a > b ? a : b;
System.out.println(larger);
```

### d267 · Predict the output

What does this print? Write every line before you check.

```java
int n = 0;
String word = n == 1 ? "item" : "items";
System.out.println(n);
System.out.println(word);
```

### d268 · Predict the output

What does this print? Write every line before you check.

```java
int level = 2;
switch (level) {
    case 1:
    case 2:
        System.out.println("strong");
        break;
    case 3:
    case 4:
        System.out.println("pass");
    default:
        System.out.println("check");
}
```

### d269 · Predict the output

What does this print? Write every line before you check.

```java
int level = 4;
switch (level) {
    case 1:
    case 2:
        System.out.println("strong");
        break;
    case 3:
    case 4:
        System.out.println("pass");
    default:
        System.out.println("check");
}
```

### d270 · Predict the output

What does this print? Write every line before you check.

```java
int level = 5;
switch (level) {
    case 1:
    case 2:
        System.out.println("strong");
        break;
    case 3:
    case 4:
        System.out.println("pass");
    default:
        System.out.println("check");
}
```

## Unit 20: Primitives, chars & bits

### d271 · Predict the output

What does this print? Write every line before you check.

```java
char c = 'a';
System.out.println((char) (c - 32));
```

### d272 · Predict the output

What does this print? Write every line before you check.

```java
char c = 'z';
System.out.println(c - 'a' + 1);
```

### d273 · Predict the output

What does this print? Write every line before you check.

```java
System.out.println('A' + 'B');
```

### d274 · Predict the output

What does this print? Write every line before you check.

```java
System.out.println(5 & 1);
```

### d275 · Predict the output

What does this print? Write every line before you check.

```java
System.out.println(12 & 1);
```

### d276 · Predict the output

What does this print? Write every line before you check.

```java
System.out.println(~0);
```

### d277 · Predict the output

What does this print? Write every line before you check.

```java
System.out.println(3 << 2);
```

### d278 · Predict the output

What does this print? Write every line before you check.

```java
int flags = 0;
flags = flags | 4;
flags = flags | 1;
System.out.println(flags);
```

### d279 · Predict the output

What does this print? Write every line before you check.

```java
int flags = 7;
flags = flags & ~2;
System.out.println(flags);
```

## Unit 21: Algorithm traces

### d280 · Predict the output

What does this print? Write every line before you check.

```java
int n = 1234;
int reversed = 0;
while (n > 0) {
    reversed = reversed * 10 + n % 10;
    n = n / 10;
}
System.out.println(reversed);
```

### d281 · Predict the output

What does this print? Write every line before you check.

```java
int n = 907;
int reversed = 0;
while (n > 0) {
    reversed = reversed * 10 + n % 10;
    n = n / 10;
}
System.out.println(reversed);
```

### d282 · Predict the output

What does this print? Write every line before you check.

```java
int n = 5;
int reversed = 0;
while (n > 0) {
    reversed = reversed * 10 + n % 10;
    n = n / 10;
}
System.out.println(reversed);
```

### d283 · Predict the output

What does this print? Write every line before you check.

```java
int n = 0;
int digits = 1;
while (n >= 10) {
    n = n / 10;
    digits++;
}
System.out.println(digits);
```

### d284 · Predict the output

What does this print? Write every line before you check.

```java
int n = 9;
int digits = 1;
while (n >= 10) {
    n = n / 10;
    digits++;
}
System.out.println(digits);
```

### d285 · Predict the output

What does this print? Write every line before you check.

```java
int n = 10000;
int digits = 1;
while (n >= 10) {
    n = n / 10;
    digits++;
}
System.out.println(digits);
```

### d286 · Predict the output

What does this print? Write every line before you check.

```java
int n = 9;
boolean prime = n >= 2;
for (int d = 2; d * d <= n; d++) {
    if (n % d == 0) {
        prime = false;
        break;
    }
}
System.out.println(prime);
```

### d287 · Predict the output

What does this print? Write every line before you check.

```java
int n = 13;
boolean prime = n >= 2;
for (int d = 2; d * d <= n; d++) {
    if (n % d == 0) {
        prime = false;
        break;
    }
}
System.out.println(prime);
```

### d288 · Predict the output

What does this print? Write every line before you check.

```java
int n = 25;
boolean prime = n >= 2;
for (int d = 2; d * d <= n; d++) {
    if (n % d == 0) {
        prime = false;
        break;
    }
}
System.out.println(prime);
```

### d289 · Predict the output

What does this print? Write every line before you check.

```java
int a = 12;
int b = 18;
int steps = 0;
while (a != b) {
    if (a > b) {
        a = a - b;
    } else {
        b = b - a;
    }
    steps++;
}
System.out.println(a);
System.out.println(steps);
```

### d290 · Predict the output

What does this print? Write every line before you check.

```java
int a = 7;
int b = 21;
int steps = 0;
while (a != b) {
    if (a > b) {
        a = a - b;
    } else {
        b = b - a;
    }
    steps++;
}
System.out.println(a);
System.out.println(steps);
```

### d291 · Predict the output

What does this print? Write every line before you check.

```java
int a = 9;
int b = 4;
int steps = 0;
while (a != b) {
    if (a > b) {
        a = a - b;
    } else {
        b = b - a;
    }
    steps++;
}
System.out.println(a);
System.out.println(steps);
```

### d292 · Predict the output

What does this print? Write every line before you check.

```java
for (int k = 9; k <= 15; k++) {
    if (k % 15 == 0) {
        System.out.println("FizzBuzz");
    } else if (k % 3 == 0) {
        System.out.println("Fizz");
    } else if (k % 5 == 0) {
        System.out.println("Buzz");
    } else {
        System.out.println(k);
    }
}
```

### d293 · Predict the output

What does this print? Write every line before you check.

```java
for (int k = 1; k <= 5; k++) {
    if (k % 15 == 0) {
        System.out.println("FizzBuzz");
    } else if (k % 3 == 0) {
        System.out.println("Fizz");
    } else if (k % 5 == 0) {
        System.out.println("Buzz");
    } else {
        System.out.println(k);
    }
}
```

### d294 · Predict the output

What does this print? Write every line before you check.

```java
int a = 4;
int b = 9;
int c = 2;
int max = a;
if (b > max) {
    max = b;
}
if (c > max) {
    max = c;
}
System.out.println(max);
```

### d295 · Predict the output

What does this print? Write every line before you check.

```java
int a = 5;
int b = 5;
int c = 1;
int max = a;
if (b > max) {
    max = b;
}
if (c > max) {
    max = c;
}
System.out.println(max);
```

## Unit 04: Arithmetic & integer division

### d296 · Find the off-by-one

Requirement: Print the number of full boxes of 6 needed for 20 eggs, rounding up (should be 4). What does this code actually print, and what is the smallest fix?

```java
int eggs = 20;
int boxes = eggs / 6;
System.out.println(boxes);
```

## Unit 05: Types & conversions

### d297 · Find the off-by-one

Requirement: Print the average of 7 and 8 (should be 7.5). What does this code actually print, and what is the smallest fix?

```java
int a = 7;
int b = 8;
double average = (a + b) / 2;
System.out.println(average);
```

## Unit 08: Decisions with if/else

### d298 · Find the off-by-one

Requirement: Print "pass" for 50 or more and "fail" otherwise. What does this code actually print, and what is the smallest fix?

```java
int score = 50;
if (score > 50) {
    System.out.println("pass");
} else {
    System.out.println("fail");
}
```

## Unit 12: Counted loops with for

### d299 · Find the off-by-one

Requirement: Print the 7 times table from 7 x 1 to 7 x 10 (ten lines). What does this code actually print, and what is the smallest fix?

```java
for (int k = 1; k < 10; k = k + 1) {
    System.out.println(7 * k);
}
```

## Unit 14: Nested loops & loop control

### d300 · Find the off-by-one

Requirement: Print 3 rows of exactly 4 stars. What does this code actually print, and what is the smallest fix?

```java
for (int r = 1; r <= 3; r = r + 1) {
    for (int c = 1; c <= 4; c = c + 1) {
        System.out.print("*");
    }
}
System.out.println();
```

## Unit 21: Algorithm traces

### d301 · Find the off-by-one

Requirement: Count the digits of 0 (should be 1). What does this code actually print, and what is the smallest fix?

```java
int n = 0;
int digits = 0;
while (n > 0) {
    n = n / 10;
    digits++;
}
System.out.println(digits);
```

# Answer key

**d001**

```text
7
6
```

b received a copy of 3 when it was declared. Changing a later does not change b, so b doubles the copy.

**d002**

```text
7
10
```

b received a copy of 5 when it was declared. Changing a later does not change b, so b doubles the copy.

**d003**

```text
17
14
```

b received a copy of 7 when it was declared. Changing a later does not change b, so b doubles the copy.

**d004**

```text
6
0
```

b received a copy of 0 when it was declared. Changing a later does not change b, so b doubles the copy.

**d005**

```text
13
24
```

b received a copy of 12 when it was declared. Changing a later does not change b, so b doubles the copy.

**d006**

```text
9
9
```

x = y replaces 4 with 9, so the original 4 is gone before y = x runs. Both end as 9. A swap needs a third variable to keep the old value.

**d007**

```text
2
2
```

x = y replaces 1 with 2, so the original 1 is gone before y = x runs. Both end as 2. A swap needs a third variable to keep the old value.

**d008**

```text
3
3
```

x = y replaces 8 with 3, so the original 8 is gone before y = x runs. Both end as 3. A swap needs a third variable to keep the old value.

**d009**

```text
10
```

Each assignment reads the current total, adds, and stores the result. Trace it in a value table one line at a time.

**d010**

```text
13
```

Each assignment reads the current total, adds, and stores the result. Trace it in a value table one line at a time.

**d011**

```text
11
```

Each assignment reads the current total, adds, and stores the result. Trace it in a value table one line at a time.

**d012**

```text
3
```

Both operands are int, so the fraction is discarded: 17 / 5 is 3.

**d013**

```text
2
```

Remainder: 5 fits 3 times into 17 (15), leaving 2.

**d014**

```text
2
```

int division discards the .5.

**d015**

```text
0
```

5 does not fit into 2 at all, so int division gives 0.

**d016**

```text
0
```

An exact fit leaves remainder 0.

**d017**

```text
3
```

When the left value is smaller, the remainder is the left value itself.

**d018**

```text
14
```

* is done before +: 3 * 4 is 12, then 2 + 12.

**d019**

```text
20
```

Parentheses first: 5 * 4.

**d020**

```text
3
```

Same-level operators run left to right: (10 - 4) - 3.

**d021**

```text
50
```

/ and * share a level and run left to right: (20 / 2) * 5.

**d022**

```text
2
```

Parentheses first: 20 / 10.

**d023**

```text
28
```

29 / 4 is 7 (int), then 7 * 4 is 28, not 29.

**d024**

```text
1
```

This rebuilds the remainder by hand: 29 - 28.

**d025**

```text
8
```

Adding (divisor - 1) before int division rounds up: full groups needed for 29 items is 8.

**d026**

```text
11
```

/ before +: 8 / 2 is 4, then 7 + 4.

**d027**

```text
7
```

Parentheses first: 15 / 2 in int division is 7.

**d028**

```text
10
```

100 % 10 is 0 and 100 / 10 is 10.

**d029**

```text
52
```

52 full weeks in 365 days.

**d030**

```text
1
```

365 days is 52 weeks and 1 extra day.

**d031**

```text
-3
```

Java int division truncates toward zero, so -3.5 becomes -3.

**d032**

```text
4
5
```

/ gives the number of full bracelets and % the beads left over. Check: full * 6 + leftover = 29.

**d033**

```text
4
0
```

/ gives the number of full bracelets and % the beads left over. Check: full * 6 + leftover = 24.

**d034**

```text
0
5
```

/ gives the number of full bracelets and % the beads left over. Check: full * 6 + leftover = 5.

**d035**

```text
0
0
```

/ gives the number of full bracelets and % the beads left over. Check: full * 6 + leftover = 0.

**d036**

```text
3.0
```

7 / 2 is int division (3) BEFORE the result is stored, then widened to 3.0.

**d037**

```text
3.5
```

The cast converts 7 first, so the division is done in double: 3.5.

**d038**

```text
3.0
```

The parentheses force int division first (3); the cast only widens 3 to 3.0.

**d039**

```text
3.5
```

7.0 is a double literal, so the division keeps the fraction.

**d040**

```text
3
```

A cast to int truncates; it does not round.

**d041**

```text
-3
```

Truncation goes toward zero, so -3.99 becomes -3.

**d042**

```text
0.30000000000000004
```

Most decimal fractions cannot be stored exactly in binary, so the sum is very slightly off.

**d043**

```text
false
```

Because of the tiny representation error, == on doubles is unreliable. Compare with a tolerance instead.

**d044**

```text
-2147483648
```

int cannot hold more than 2147483647. Adding 1 wraps around to the most negative int, silently.

**d045**

```text
-1794967296
```

The true answer, 2,500,000,000, is larger than int allows, so it overflows and wraps.

**d046**

```text
-1794967296
```

Storing into long is too late: the multiplication was already done in int and overflowed.

**d047**

```text
2500000000
```

The L makes one operand long, so the multiplication is done in long and fits.

**d048**

```text
111
12
```

With a String, + joins text ("111"). With an int, + adds (12).

**d049**

```text
33
123
```

+ runs left to right. 1 + 2 is 3, then joins "3". In the second line text comes first, so everything after it is joined.

**d050**

```text
false
true
```

Both limits are inclusive (>= and <=). Test the values just below, at and just above each limit.

**d051**

```text
true
false
```

Both limits are inclusive (>= and <=). Test the values just below, at and just above each limit.

**d052**

```text
true
false
```

Both limits are inclusive (>= and <=). Test the values just below, at and just above each limit.

**d053**

```text
false
true
```

Both limits are inclusive (>= and <=). Test the values just below, at and just above each limit.

**d054**

```text
true
false
```

&& is true only when both sides are true; || is true when at least one side is true. Use equals, not ==, to compare String contents.

**d055**

```text
false
true
```

&& is true only when both sides are true; || is true when at least one side is true. Use equals, not ==, to compare String contents.

**d056**

```text
false
true
```

&& is true only when both sides are true; || is true when at least one side is true. Use equals, not ==, to compare String contents.

**d057**

```text
false
```

&& stops as soon as the left side is false, so 30 / sessions is never evaluated and no division by zero happens. This is short-circuit evaluation.

**d058**

```text
It stops with ArithmeticException: / by zero
```

Order matters. The division is on the left, so it runs first and divides by zero before the guard is checked. Put the guard first.

**d059**

```text
true
false
false
```

== compares values; != is its opposite. a < b || a > b means "different", so it always matches !=.

**d060**

```text
false
true
true
```

== compares values; != is its opposite. a < b || a > b means "different", so it always matches !=.

**d061**

```text
A
done
```

An else-if chain runs only the FIRST true branch, then continues after the whole chain. "done" always prints.

**d062**

```text
B
done
```

An else-if chain runs only the FIRST true branch, then continues after the whole chain. "done" always prints.

**d063**

```text
B
done
```

An else-if chain runs only the FIRST true branch, then continues after the whole chain. "done" always prints.

**d064**

```text
C
done
```

An else-if chain runs only the FIRST true branch, then continues after the whole chain. "done" always prints.

**d065**

```text
A
done
```

An else-if chain runs only the FIRST true branch, then continues after the whole chain. "done" always prints.

**d066**

```text
A
B
done
```

These are two separate ifs, not a chain. Each is tested on its own, so a high score can print both letters.

**d067**

```text
B
done
```

These are two separate ifs, not a chain. Each is tested on its own, so a high score can print both letters.

**d068**

```text
done
```

These are two separate ifs, not a chain. Each is tested on its own, so a high score can print both letters.

**d069**

```text
checked
```

Without braces, only the ONE statement after if belongs to it. The indentation of "checked" is misleading; it always runs.

**d070**

```text
big
checked
```

Without braces, only the ONE statement after if belongs to it. The indentation of "checked" is misleading; it always runs.

**d071**

```text
big
```

The semicolon after the condition is an empty statement and is the whole body of the if. The block underneath is not part of it, so "big" always prints.

**d072**

```text
big
```

The semicolon after the condition is an empty statement and is the whole body of the if. The block underneath is not part of it, so "big" always prints.

**d073**

```text
0
1
2
after the loop:
3
```

Test, body, update, test again. When the test is false the body is skipped and the loop ends. A loop whose first test is false runs zero times.

**d074**

```text
1
4
7
after the loop:
10
```

Test, body, update, test again. When the test is false the body is skipped and the loop ends. A loop whose first test is false runs zero times.

**d075**

```text
after the loop:
5
```

Test, body, update, test again. When the test is false the body is skipped and the loop ends. A loop whose first test is false runs zero times.

**d076**

```text
2
4
6
8
after the loop:
10
```

Test, body, update, test again. When the test is false the body is skipped and the loop ends. A loop whose first test is false runs zero times.

**d077**

```text
after the loop:
10
```

Test, body, update, test again. When the test is false the body is skipped and the loop ends. A loop whose first test is false runs zero times.

**d078**

```text
body visits: 5
condition tests: 6
```

The condition is tested once before every body visit, plus one final time when it is false. So tests = visits + 1.

**d079**

```text
body visits: 1
condition tests: 2
```

The condition is tested once before every body visit, plus one final time when it is false. So tests = visits + 1.

**d080**

```text
body visits: 6
condition tests: 7
```

The condition is tested once before every body visit, plus one final time when it is false. So tests = visits + 1.

**d081**

```text
30
```

The body runs once for each day from 1 through 3, adding 10 each time.

**d082**

```text
40
```

The body runs once for each day from 1 through 4, adding 10 each time.

**d083**

```text
5
```

Starts at 0, stops before 5: exactly 5 visits. This is the most common counted loop.

**d084**

```text
6
```

Starts at 0 and includes 5: one extra visit. This is the classic off-by-one.

**d085**

```text
5
```

Starts at 1 and includes 5: exactly 5 visits.

**d086**

```text
4
```

Starts at 1 but stops before 5: one visit short.

**d087**

```text
5
```

Counts down from 5 to 1: 5 visits.

**d088**

```text
3
```

Steps of 2 visit 0, 2, 4, ... while below 5.

**d089**

```text
0
```

The first test is already false, so the body never runs.

**d090**

```text
8
```

Starts at 0, stops before 8: exactly 8 visits. This is the most common counted loop.

**d091**

```text
9
```

Starts at 0 and includes 8: one extra visit. This is the classic off-by-one.

**d092**

```text
8
```

Starts at 1 and includes 8: exactly 8 visits.

**d093**

```text
7
```

Starts at 1 but stops before 8: one visit short.

**d094**

```text
8
```

Counts down from 8 to 1: 8 visits.

**d095**

```text
4
```

Steps of 2 visit 0, 2, 4, ... while below 8.

**d096**

```text
0
```

The first test is already false, so the body never runs.

**d097**

```text
1
3
6
10
final total:
10
```

total is declared outside the loop, so it keeps growing and survives after it. week exists only inside the loop.

**d098**

```text
1
final total:
1
```

total is declared outside the loop, so it keeps growing and survives after it. week exists only inside the loop.

**d099**

```text
final total:
0
```

total is declared outside the loop, so it keeps growing and survives after it. week exists only inside the loop.

**d100**

```text
3
2
1
```

do/while runs the body first and tests afterwards, so it always runs at least once, even when the condition starts false.

**d101**

```text
3
2
1
```

A while loop tests first. Compare with the do/while version of the same numbers: they differ only when the first test is false.

**d102**

```text
0
```

do/while runs the body first and tests afterwards, so it always runs at least once, even when the condition starts false.

**d103**

```text
(nothing is printed)
```

A while loop tests first. Compare with the do/while version of the same numbers: they differ only when the first test is false.

**d104**

```text
5
```

do/while runs the body first and tests afterwards, so it always runs at least once, even when the condition starts false.

**d105**

```text
5
```

A while loop tests first. Compare with the do/while version of the same numbers: they differ only when the first test is false.

**d106**

```text
12
```

The inner loop restarts completely for every outer visit: rows times cols. If either is 0, the inner body never runs.

**d107**

```text
10
```

The inner loop restarts completely for every outer visit: rows times cols. If either is 0, the inner body never runs.

**d108**

```text
0
```

The inner loop restarts completely for every outer visit: rows times cols. If either is 0, the inner body never runs.

**d109**

```text
0
```

The inner loop restarts completely for every outer visit: rows times cols. If either is 0, the inner body never runs.

**d110**

```text
6
```

The inner bound depends on r: 0, then 1, then 2 ... visits. The total is 0 + 1 + ... + (n - 1), a triangle, not n * n.

**d111**

```text
15
```

The inner bound depends on r: 0, then 1, then 2 ... visits. The total is 0 + 1 + ... + (n - 1), a triangle, not n * n.

**d112**

```text
*
**
***
```

Row r prints r stars, then println ends the line. print does not end the line; println() with nothing inside does.

**d113**

```text
*
**
```

Row r prints r stars, then println ends the line. print does not end the line; println() with nothing inside does.

**d114**

```text
1
2
4
5
```

continue skips the rest of this visit only. The loop goes on to the next seat.

**d115**

```text
1
2
end
```

break leaves the loop completely. Execution continues after the loop.

**d116**

```text
1-1
2-1
```

An unlabelled break leaves only the innermost loop. The outer loop carries on with the next row.

**d117**

```text
6
5
```

Postfix a++ gives the OLD value (5) to b, then increases a.

**d118**

```text
6
6
```

Prefix ++a increases a first, then gives the NEW value (6) to b.

**d119**

```text
20
```

x += 3 means x = x + 3 (10); x *= 2 doubles it.

**d120**

```text
3
```

x /= 2 is int division: 7 / 2 is 3.

**d121**

```text
5
```

The whole right side is computed first: x = x - (3 + 2).

**d122**

```text
1
```

Each count-- subtracts 1.

**d123**

```text
full
```

The ternary picks the first value when the condition is true, otherwise the second.

**d124**

```text
one
two
```

In a classic switch, execution falls through into the following cases until a break. case 1 has no break, so it continues into case 2.

**d125**

```text
two
```

In a classic switch, execution falls through into the following cases until a break. case 1 has no break, so it continues into case 2.

**d126**

```text
three
other
```

In a classic switch, execution falls through into the following cases until a break. case 1 has no break, so it continues into case 2.

**d127**

```text
other
```

In a classic switch, execution falls through into the following cases until a break. case 1 has no break, so it continues into case 2.

**d128**

```text
weekday
```

Arrow cases never fall through. The switch expression produces exactly one value.

**d129**

```text
weekend
```

Arrow cases never fall through. The switch expression produces exactly one value.

**d130**

```text
10
```

i++ adds 1 after each visit. Count the values from the start up to and including 10.

**d131**

```text
7
```

i++ adds 1 after each visit. Count the values from the start up to and including 10.

**d132**

```text
66
```

A char is stored as a number. 'A' is 65, so c + 1 is the int 66.

**d133**

```text
B
```

Casting 66 back to char gives the next letter.

**d134**

```text
7
```

Digit characters are consecutive, so '7' - '0' is the number 7.

**d135**

```text
2
```

6 is 110 and 3 is 011 in binary. & keeps bits set in both: 010.

**d136**

```text
7
```

| keeps bits set in either: 111.

**d137**

```text
5
```

^ keeps bits set in exactly one: 101.

**d138**

```text
16
```

Shifting left by 4 multiplies by 2 four times.

**d139**

```text
10
```

Shifting right by 2 divides by 4 (for non-negative values).

**d140**

```text
3000000000
```

Underscores make long literals readable; they are ignored by the compiler.

**d141**

```text
19
```

n % 10 takes the last digit and n / 10 removes it. For 0 the loop never runs, so the sum stays 0.

**d142**

```text
16
```

n % 10 takes the last digit and n / 10 removes it. For 0 the loop never runs, so the sum stays 0.

**d143**

```text
0
```

n % 10 takes the last digit and n / 10 removes it. For 0 the loop never runs, so the sum stays 0.

**d144**

```text
18 12
12 6
6 0
gcd 6
```

Each step replaces (a, b) with (b, a % b). Common divisors are preserved, and b shrinks until it is 0.

**d145**

```text
5 2
2 1
1 0
gcd 1
```

Each step replaces (a, b) with (b, a % b). Common divisors are preserved, and b shrinks until it is 0.

**d146**

```text
12 0
gcd 12
```

Each step replaces (a, b) with (b, a % b). Common divisors are preserved, and b shrinks until it is 0.

**d147**

```text
4
```

This counts the divisors of n. A prime has exactly 2: 1 and itself.

**d148**

```text
2
```

This counts the divisors of n. A prime has exactly 2: 1 and itself.

**d149**

```text
24
```

Factorial starts the product at 1, not 0. For n below 2 the loop never runs, so the result is 1.

**d150**

```text
1
```

Factorial starts the product at 1, not 0. For n below 2 the loop never runs, so the result is 1.

**d151**

```text
1
2
3
4
```

< 5 stops before 5. Fix: i <= 5. Always test the last value the requirement names.

**d152**

```text
-
-
-
-
```

Starting at 0 and including 3 gives 4 visits. Fix: i < 3 (or start at 1 with <= 3).

**d153**

```text
3
2
1
0
```

>= 0 also prints 0. Fix: i > 0, or i >= 1.

**d154**

```text
6
```

day 4 is never added. Fix: day <= 4. Check the endpoint with a tiny case you can add by hand.

**d155**

```text
3
2
1
0
Go
```

The loop also prints 0. Fix: n > 0. Write the expected output first, then compare line by line.

**d156**

```text
2
4
6
8
```

Stops before 10. Fix: i <= 10. The last even value must pass the test.

**d157**

```text
####
####
```

The inner loop runs 4 times per row. Fix: s < 3. Off-by-one errors in the inner loop are multiplied by the number of rows.

**d158**

```text
10
```

k runs 0 to 4, so 5 is missing and 0 is added for nothing. Fix: k = 1; k <= n.

**d159**

```text
0
1
2
3
```

Starting at 0 with <= 3 visits 0, 1, 2, 3: four attempts. Fix: < 3, or start at 1 with <= 3. Decide what the counter means first.

**d160**

```text

*
**
```

c < r prints one star too few on every row, so row 1 is empty. Fix: c <= r.

**d161**

```text
9
2
```

Trace a and b in a table. Each line uses the values stored at that moment, so after three lines the two values have swapped without a third variable.

**d162**

```text
6
6
```

Trace a and b in a table. Each line uses the values stored at that moment, so after three lines the two values have swapped without a third variable.

**d163**

```text
1
10
```

Trace a and b in a table. Each line uses the values stored at that moment, so after three lines the two values have swapped without a third variable.

**d164**

```text
4
0
```

Trace a and b in a table. Each line uses the values stored at that moment, so after three lines the two values have swapped without a third variable.

**d165**

```text
5
15
```

Trace a and b in a table. Each line uses the values stored at that moment, so after three lines the two values have swapped without a third variable.

**d166**

```text
2
3
1
```

keep saves the old x before it is overwritten, so the values rotate one place: x gets y, y gets z, z gets the old x.

**d167**

```text
0
4
7
```

keep saves the old x before it is overwritten, so the values rotate one place: x gets y, y gets z, z gets the old x.

**d168**

```text
5
9
5
```

keep saves the old x before it is overwritten, so the values rotate one place: x gets y, y gets z, z gets the old x.

**d169**

```text
81
```

Each line reads the current score, calculates, then replaces it. score * score squares the value stored at that moment.

**d170**

```text
1
```

Each line reads the current score, calculates, then replaces it. score * score squares the value stored at that moment.

**d171**

```text
49
```

Each line reads the current score, calculates, then replaces it. score * score squares the value stored at that moment.

**d172**

```text
0
```

An even number leaves remainder 0 when divided by 2.

**d173**

```text
1
```

An odd number leaves remainder 1 when divided by 2. This is how a program tests for odd and even.

**d174**

```text
6
```

% 10 gives the last digit of a whole number.

**d175**

```text
409
```

/ 10 removes the last digit.

**d176**

```text
0
```

/ 100 drops two digits (40), then % 10 takes the last of those: the hundreds digit.

**d177**

```text
62
```

3725 seconds hold 62 full minutes.

**d178**

```text
5
```

After 62 full minutes, 5 seconds are left.

**d179**

```text
100
```

(a / b) * b + a % b always rebuilds a: 98 + 2.

**d180**

```text
5
```

* and / first: 2 * 3 = 6 and 4 / 2 = 2, then left to right: 1 + 6 - 2.

**d181**

```text
-1
```

Parentheses first: 3 * -1 = -3, then -3 / 2 truncates toward zero to -1.

**d182**

```text
4
```

8 / 3 is 2 and 8 % 3 is 2.

**d183**

```text
0
```

0 divided by 5 leaves nothing over.

**d184**

```text
0
```

Everything divides exactly by 1.

**d185**

```text
2
```

* and % share a level and run left to right: 6 % 4.

**d186**

```text
6
```

Parentheses first: 3 % 4 is 3, then 2 * 3.

**d187**

```text
6
2
7
```

Full rows round down; rows needed rounds up. They differ only when there is a part-filled row (extra is not 0).

**d188**

```text
5
0
5
```

Full rows round down; rows needed rounds up. They differ only when there is a part-filled row (extra is not 0).

**d189**

```text
0
3
1
```

Full rows round down; rows needed rounds up. They differ only when there is a part-filled row (extra is not 0).

**d190**

```text
5.0
```

int widens to double automatically, and a double always prints with a decimal point.

**d191**

```text
28
```

0.29 * 100 is stored as 28.999999999999996, and the cast truncates it to 28, so a cent is lost. Money is unsafe in double.

**d192**

```text
2.0
```

Both operands are int, so 10 / 4 is 2 before widening to 2.0.

**d193**

```text
2.5
```

Converting one operand first keeps the fraction: 2.5.

**d194**

```text
7.0
```

The cast threw away .9 for good. Widening back gives 7.0, not 7.9.

**d195**

```text
-1294967296
```

Narrowing keeps only the low 32 bits, so a value too big for int comes out as an unrelated, even negative, number.

**d196**

```text
2147483647
```

Overflow works downwards too: one below the smallest int wraps to the largest.

**d197**

```text
1.0
```

This one happens to come out exact. Do not rely on luck: the next drill shows a case that does not.

**d198**

```text
0.30000000000000004
```

0.1 cannot be stored exactly, and multiplying shows the error.

**d199**

```text
2.0
```

Left to right: 10 / 4 is int division (2), then 2 * 1.0 is 2.0. The double arrived too late.

**d200**

```text
false
true
```

Work each comparison out separately, then combine. A value can be neither comfortable nor extreme.

**d201**

```text
false
false
```

Work each comparison out separately, then combine. A value can be neither comfortable nor extreme.

**d202**

```text
true
false
```

Work each comparison out separately, then combine. A value can be neither comfortable nor extreme.

**d203**

```text
true
false
```

Work each comparison out separately, then combine. A value can be neither comfortable nor extreme.

**d204**

```text
false
true
```

Work each comparison out separately, then combine. A value can be neither comfortable nor extreme.

**d205**

```text
false
false
false
false
```

De Morgan's laws: NOT (a AND b) equals (NOT a) OR (NOT b), and NOT (a OR b) equals (NOT a) AND (NOT b). Lines 1-2 always match, and so do lines 3-4.

**d206**

```text
true
true
false
false
```

De Morgan's laws: NOT (a AND b) equals (NOT a) OR (NOT b), and NOT (a OR b) equals (NOT a) AND (NOT b). Lines 1-2 always match, and so do lines 3-4.

**d207**

```text
true
true
true
true
```

De Morgan's laws: NOT (a AND b) equals (NOT a) OR (NOT b), and NOT (a OR b) equals (NOT a) AND (NOT b). Lines 1-2 always match, and so do lines 3-4.

**d208**

```text
true
true
false
```

Compute each boolean first. != between two booleans is true exactly when they differ.

**d209**

```text
false
false
false
```

Compute each boolean first. != between two booleans is true exactly when they differ.

**d210**

```text
both positive
```

Follow one path: the outer test chooses a branch, and only then is the inner test checked.

**d211**

```text
only x
```

Follow one path: the outer test chooses a branch, and only then is the inner test checked.

**d212**

```text
only y
```

Follow one path: the outer test chooses a branch, and only then is the inner test checked.

**d213**

```text
neither
```

Follow one path: the outer test chooses a branch, and only then is the inner test checked.

**d214**

```text
B
end
```

Dangling else: without braces, an else belongs to the nearest if, here (y > 0), whatever the indentation suggests. Braces remove the doubt.

**d215**

```text
end
```

Dangling else: without braces, an else belongs to the nearest if, here (y > 0), whatever the indentation suggests. Braces remove the doubt.

**d216**

```text
child
```

Check both edges of the middle band: 13 and 19 are teen; 12 and 20 are not.

**d217**

```text
teen
```

Check both edges of the middle band: 13 and 19 are teen; 12 and 20 are not.

**d218**

```text
teen
```

Check both edges of the middle band: 13 and 19 are teen; 12 and 20 are not.

**d219**

```text
adult
```

Check both edges of the middle band: 13 and 19 are teen; 12 and 20 are not.

**d220**

```text
3
```

Halving until 1 counts how many times n can be divided by 2. Doubling n adds only about one more step: the idea behind binary search in Block 2.

**d221**

```text
2
```

Halving until 1 counts how many times n can be divided by 2. Doubling n adds only about one more step: the idea behind binary search in Block 2.

**d222**

```text
0
```

Halving until 1 counts how many times n can be divided by 2. Doubling n adds only about one more step: the idea behind binary search in Block 2.

**d223**

```text
10
5
```

The loop stops the first time total reaches the target. Trace total and next together, and remember the final false test.

**d224**

```text
1
2
```

The loop stops the first time total reaches the target. Trace total and next together, and remember the final false test.

**d225**

```text
0
1
```

The loop stops the first time total reaches the target. Trace total and next together, and remember the final false test.

**d226**

```text
20
17
14
11
8
5
2
```

The loop stops as soon as left is 0 or below, so the last printed value is the last positive one.

**d227**

```text
9
```

The loop stops as soon as left is 0 or below, so the last printed value is the last positive one.

**d228**

```text
3
```

Starts at 0, stops before 3: exactly 3 visits. This is the most common counted loop.

**d229**

```text
4
```

Starts at 0 and includes 3: one extra visit. This is the classic off-by-one.

**d230**

```text
3
```

Starts at 1 and includes 3: exactly 3 visits.

**d231**

```text
2
```

Starts at 1 but stops before 3: one visit short.

**d232**

```text
3
```

Counts down from 3 to 1: 3 visits.

**d233**

```text
2
```

Steps of 2 visit 0, 2, 4, ... while below 3.

**d234**

```text
0
```

The first test is already false, so the body never runs.

**d235**

```text
10
```

Starts at 0, stops before 10: exactly 10 visits. This is the most common counted loop.

**d236**

```text
11
```

Starts at 0 and includes 10: one extra visit. This is the classic off-by-one.

**d237**

```text
10
```

Starts at 1 and includes 10: exactly 10 visits.

**d238**

```text
9
```

Starts at 1 but stops before 10: one visit short.

**d239**

```text
10
```

Counts down from 10 to 1: 10 visits.

**d240**

```text
5
```

Steps of 2 visit 0, 2, 4, ... while below 10.

**d241**

```text
0
```

The first test is already false, so the body never runs.

**d242**

```text
32
```

Doubling n times starting from 1 gives 2 to the power n.

**d243**

```text
25
16
9
4
1
```

A countdown visits the same values as a count-up, in reverse order.

**d244**

```text
8
```

Doubling n times starting from 1 gives 2 to the power n.

**d245**

```text
9
4
1
```

A countdown visits the same values as a count-up, in reverse order.

**d246**

```text
0
```

A loop that tests before the body runs zero times when the first value is already the stop value.

**d247**

```text
1
```

do/while counts at least once, even when the first value should stop it. Choose do/while only when one visit is always correct.

**d248**

```text
4
```

A loop that tests before the body runs zero times when the first value is already the stop value.

**d249**

```text
4
```

do/while counts at least once, even when the first value should stop it. Choose do/while only when one visit is always correct.

**d250**

```text
6
```

Row r runs r times: 1 + 2 + ... + n.

**d251**

```text
9
```

Every row runs n times: n * n.

**d252**

```text
6
```

Row r starts at c = r, so it runs n - r times: n + (n - 1) + ... + 1.

**d253**

```text
10
```

Row r runs r times: 1 + 2 + ... + n.

**d254**

```text
16
```

Every row runs n times: n * n.

**d255**

```text
10
```

Row r starts at c = r, so it runs n - r times: n + (n - 1) + ... + 1.

**d256**

```text
1
12
123
```

line starts empty on every row and joins one number per inner visit. + with a String joins rather than adds.

**d257**

```text
1
12
```

line starts empty on every row and joins one number per inner visit. + with a String joins rather than adds.

**d258**

```text
9
```

continue skips the addition for multiples, but the loop still visits every k.

**d259**

```text
11
```

continue skips the addition for multiples, but the loop still visits every k.

**d260**

```text
5
```

break stops at the FIRST match, so later matches are never seen. found keeps that first value.

**d261**

```text
7
```

i++ gives 3 and then i becomes 4, so the right operand is 4: 3 + 4. Avoid writing this in real code.

**d262**

```text
8
```

++i makes i 4 first, then both operands read 4.

**d263**

```text
25
```

The whole right side is evaluated first: x = x * (2 + 3).

**d264**

```text
2
```

x %= 5 means x = x % 5.

**d265**

```text
6
```

k is 0, 1, 2, 3, and += adds each.

**d266**

```text
9
```

The ternary picks a if a > b is true, otherwise b.

**d267**

```text
0
items
```

Only exactly 1 is singular; 0 is plural in English.

**d268**

```text
strong
```

Stacked cases share one body. The body for 3 and 4 has no break, so it falls through into default as well.

**d269**

```text
pass
check
```

Stacked cases share one body. The body for 3 and 4 has no break, so it falls through into default as well.

**d270**

```text
check
```

Stacked cases share one body. The body for 3 and 4 has no break, so it falls through into default as well.

**d271**

```text
A
```

Lower-case letters are 32 code units after upper-case ones in the basic Latin range, so 'a' - 32 is 'A'.

**d272**

```text
26
```

'z' - 'a' is 25, so this gives the letter's position in the alphabet: 26.

**d273**

```text
131
```

Two chars added with + are numbers (65 + 66), not text.

**d274**

```text
1
```

x & 1 keeps only the lowest bit: 1 for odd numbers, 0 for even.

**d275**

```text
0
```

12 is even, so its lowest bit is 0.

**d276**

```text
-1
```

~ flips every bit; all ones in two's complement is -1.

**d277**

```text
12
```

Shifting left by 2 multiplies by 4.

**d278**

```text
5
```

| switches bits on: 100 | 001 = 101, which is 5.

**d279**

```text
5
```

& ~2 switches bit 2 off: 111 becomes 101.

**d280**

```text
4321
```

Each step moves the last digit of n onto the end of reversed. This reverses a sequence without storing it. A trailing zero disappears, because 0709 is just 709.

**d281**

```text
709
```

Each step moves the last digit of n onto the end of reversed. This reverses a sequence without storing it. A trailing zero disappears, because 0709 is just 709.

**d282**

```text
5
```

Each step moves the last digit of n onto the end of reversed. This reverses a sequence without storing it. A trailing zero disappears, because 0709 is just 709.

**d283**

```text
1
```

Starting at 1 handles 0, which has one digit. Each division removes one more digit.

**d284**

```text
1
```

Starting at 1 handles 0, which has one digit. Each division removes one more digit.

**d285**

```text
5
```

Starting at 1 handles 0, which has one digit. Each division removes one more digit.

**d286**

```text
false
```

Only divisors up to the square root need checking. d * d <= n (not <) matters for squares such as 9 and 25.

**d287**

```text
true
```

Only divisors up to the square root need checking. d * d <= n (not <) matters for squares such as 9 and 25.

**d288**

```text
false
```

Only divisors up to the square root need checking. d * d <= n (not <) matters for squares such as 9 and 25.

**d289**

```text
6
2
```

GCD by subtraction: replace the larger value with the difference. It gives the same answer as the modulo version, in more steps.

**d290**

```text
7
2
```

GCD by subtraction: replace the larger value with the difference. It gives the same answer as the modulo version, in more steps.

**d291**

```text
1
5
```

GCD by subtraction: replace the larger value with the difference. It gives the same answer as the modulo version, in more steps.

**d292**

```text
Fizz
Buzz
11
Fizz
13
14
FizzBuzz
```

The 15 test must come first. If the 3 test came first, 15 would print Fizz and the FizzBuzz branch would never run.

**d293**

```text
1
2
Fizz
4
Buzz
```

The 15 test must come first. If the 3 test came first, 15 would print Fizz and the FizzBuzz branch would never run.

**d294**

```text
9
```

Start with the first value as the best so far, then let each later value replace it only if it is larger.

**d295**

```text
5
```

Start with the first value as the best so far, then let each later value replace it only if it is larger.

**d296**

```text
3
```

Integer division rounds down to 3. Rounding up needs (eggs + 6 - 1) / 6.

**d297**

```text
7.0
```

(a + b) / 2 is int division before the result is stored. Fix: (a + b) / 2.0, or cast one operand first.

**d298**

```text
fail
```

> 50 rejects exactly 50. Fix: >= 50. Always test the boundary value the requirement names.

**d299**

```text
7
14
21
28
35
42
49
56
63
```

Only nine lines: 70 is missing. Fix: k <= 10.

**d300**

```text
************
```

The println is outside the outer loop, so all 12 stars land on one line. Move it inside the outer loop, after the inner loop.

**d301**

```text
0
```

The loop never runs for 0. Fix: start digits at 1 and loop while n >= 10.
