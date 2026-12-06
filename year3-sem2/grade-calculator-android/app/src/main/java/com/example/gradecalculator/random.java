package com.example.gradecalculator;

import android.os.Bundle;
import android.text.Editable;
import android.text.TextWatcher;
import android.widget.EditText;
import android.widget.TextView;
import androidx.appcompat.app.AppCompatActivity;
/*
public class MainActivity extends AppCompatActivity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main2);

        EditText etSubject1 = findViewById(R.id.etSubject1);
        TextView tvGrade1 = findViewById(R.id.tvGrade1);

        EditText etSubject2 = findViewById(R.id.etSubject2);
        TextView tvGrade2 = findViewById(R.id.tvGrade2);

        EditText etSubject3 = findViewById(R.id.etSubject3);
        TextView tvGrade3 = findViewById(R.id.tvGrade3);

        EditText etSubject4 = findViewById(R.id.etSubject4);
        TextView tvGrade4 = findViewById(R.id.tvGrade4);

        // Setup dynamic grading for each subject
        setupDynamicGrading(etSubject1, tvGrade1);
        setupDynamicGrading(etSubject2, tvGrade2);
        setupDynamicGrading(etSubject3, tvGrade3);
        setupDynamicGrading(etSubject4, tvGrade4);
    }


    // ----------------------------------------------------
    // 🔥 Dynamic Grade Calculation for any EditText
    // ----------------------------------------------------
    private void setupDynamicGrading(EditText editText, TextView gradeView) {

        editText.addTextChangedListener(new TextWatcher() {
            @Override
            public void beforeTextChanged(CharSequence s, int start, int count, int after) {}

            @Override
            public void onTextChanged(CharSequence s, int start, int before, int count) {}

            @Override
            public void afterTextChanged(Editable s) {
                String input = s.toString().trim();

                // If field is empty → clear grade
                if (input.isEmpty()) {
                    gradeView.setText("");
                    return;
                }

                try {
                    int marks = Integer.parseInt(input);

                    String grade;
                    if (marks >= 80 && marks <= 100) grade = "A";
                    else if (marks >= 60) grade = "B";
                    else if (marks >= 50) grade = "C";
                    else if (marks >= 40) grade = "D";
                    else grade = "F";

                    gradeView.setText(grade);

                } catch (NumberFormatException e) {
                    gradeView.setText("Invalid");
                }
            }
        });
    }
}
 */

/*  package com.example.gradecalculator;

import android.os.Bundle;
import android.text.Editable;
import android.text.TextWatcher;
import android.widget.EditText;
import android.widget.TextView;
import androidx.appcompat.app.AppCompatActivity;

 */

public class random extends AppCompatActivity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        // Get references to all EditTexts and TextViews for 5 subjects
        EditText etSubject1 = findViewById(R.id.etSubject1);
        TextView tvGrade1 = findViewById(R.id.tvGrade1);

        EditText etSubject2 = findViewById(R.id.etSubject2);
        TextView tvGrade2 = findViewById(R.id.tvGrade2);

        EditText etSubject3 = findViewById(R.id.etSubject3);
        TextView tvGrade3 = findViewById(R.id.tvGrade3);

        EditText etSubject4 = findViewById(R.id.etSubject4);
        TextView tvGrade4 = findViewById(R.id.tvGrade4);

        EditText etSubject5 = findViewById(R.id.etSubject5);
        TextView tvGrade5 = findViewById(R.id.tvGrade5);



        // Setup dynamic grading for each subject
        setupDynamicGrading(etSubject1, tvGrade1);
        setupDynamicGrading(etSubject2, tvGrade2);
        setupDynamicGrading(etSubject3, tvGrade3);
        setupDynamicGrading(etSubject4, tvGrade4);
        setupDynamicGrading(etSubject5, tvGrade5);
    }

    /**
     * Sets up dynamic grading for an EditText
     * The grade updates as the user types (dynamically)
     */
    private void setupDynamicGrading(EditText editText, TextView gradeTextView) {
        editText.addTextChangedListener(new TextWatcher() {
            @Override
            public void beforeTextChanged(CharSequence s, int start, int count, int after) {
                // Not needed for this assignment
            }

            @Override
            public void onTextChanged(CharSequence s, int start, int before, int count) {
                // This method is called every time the user types
                String scoreText = s.toString();

                if (scoreText.isEmpty()) {
                    // If input is empty, clear the grade
                    gradeTextView.setText("");
                } else {
                    try {
                        // Convert the text to a number
                        int score = Integer.parseInt(scoreText);

                        // Calculate the grade based on the score
                        String grade = calculateGrade(score);

                        // Display the grade
                        gradeTextView.setText(grade);

                    } catch (NumberFormatException e) {
                        // If the input is not a valid number
                        gradeTextView.setText("Invalid");
                    }
                }
            }

            @Override
            public void afterTextChanged(Editable s) {
                // Not needed for this assignment
            }
        });
    }

    /**
     * Calculates grade based on the score
     * According to the assignment grading criteria:
     * 0-39: F
     * 40-49: D
     * 50-59: C
     * 60-69: B
     * 70-100: A
     * Any other: Invalid
     */
    private String calculateGrade(int score) {
        if (score < 0) {
            return "Invalid";
        } else if (score >= 0 && score <= 39) {
            return "F";
        } else if (score >= 40 && score <= 49) {
            return "D";
        } else if (score >= 50 && score <= 59) {
            return "C";
        } else if (score >= 60 && score <= 69) {
            return "B";
        } else if (score >= 70 && score <= 100) {
            return "A";
        } else {
            return "Invalid";
        }
    }
}