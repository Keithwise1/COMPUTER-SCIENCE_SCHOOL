package org.example;

import javax.swing.*;
import javax.swing.table.DefaultTableModel;
import java.awt.*;
import java.awt.event.*;
import java.sql.*;
import java.awt.print.*;

public class StudentResultManagementSystem {

    public static void main(String[] args) {
        JFrame frame = new JFrame("Student Results");
        frame.setSize(900, 700);
        frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        frame.setLayout(new BorderLayout());

        // Create panels for student records and grades
        JPanel studentPanel = new JPanel(null);
        studentPanel.setBorder(BorderFactory.createTitledBorder(BorderFactory.createLineBorder(Color.BLACK), "Student Records", 0, 0, new Font("Arial", Font.BOLD, 16)));
        studentPanel.setPreferredSize(new Dimension(550, 360));

        JPanel gradePanel = new JPanel(null);
        gradePanel.setBorder(BorderFactory.createTitledBorder(BorderFactory.createLineBorder(Color.BLACK), "Grades", 0, 0, new Font("Arial", Font.BOLD, 16)));
        gradePanel.setPreferredSize(new Dimension(280, 360));

        // Add panels to frame
        frame.add(studentPanel, BorderLayout.WEST);
        frame.add(gradePanel, BorderLayout.EAST);

        // Create and set up student input fields
        JLabel lblID = new JLabel("Student ID:");
        lblID.setBounds(20, 30, 100, 20);
        JTextField txtID = new JTextField();
        txtID.setBounds(120, 30, 150, 25);
        studentPanel.add(lblID);
        studentPanel.add(txtID);

        JLabel lblFirstName = new JLabel("First Name:");
        lblFirstName.setBounds(20, 70, 100, 20);
        JTextField txtFirstName = new JTextField();
        txtFirstName.setBounds(120, 70, 150, 25);
        studentPanel.add(lblFirstName);
        studentPanel.add(txtFirstName);

        JLabel lblLastName = new JLabel("Last Name:");
        lblLastName.setBounds(20, 110, 100, 20);
        JTextField txtLastName = new JTextField();
        txtLastName.setBounds(120, 110, 150, 25);
        studentPanel.add(lblLastName);
        studentPanel.add(txtLastName);

        JLabel lblCourse = new JLabel("Course Code:");
        lblCourse.setBounds(20, 150, 100, 20);
        JComboBox<String> courseComboBox = new JComboBox<>(new String[]{"CS", "BIT", "BBIT"});
        courseComboBox.setBounds(120, 150, 150, 25);
        studentPanel.add(lblCourse);
        studentPanel.add(courseComboBox);

        // Separator for visual structure
        JSeparator separator = new JSeparator();
        separator.setBounds(25, 190, 250, 1);
        studentPanel.add(separator);

        // Create labels and fields for subject marks
        String[] subjects = {"Maths", "English", "Biology", "Computing", "Chemistry", "Physics", "Add Maths", "Business"};
        JTextField[] subjectFields = new JTextField[subjects.length];
        int verticalPos = 30;
        for (int i = 0; i < subjects.length; i++) {
            JLabel lblSubject = new JLabel(subjects[i] + ":");
            lblSubject.setBounds(300, verticalPos, 100, 20);
            JTextField txtSubject = new JTextField();
            txtSubject.setBounds(400, verticalPos, 120, 25);
            subjectFields[i] = txtSubject;
            studentPanel.add(lblSubject);
            studentPanel.add(txtSubject);
            verticalPos += 40;
        }

        // Total score, average, and ranking fields
        JLabel lblTotal = new JLabel("Total Score:");
        lblTotal.setBounds(20, 200, 100, 20);
        JTextField txtTotal = new JTextField();
        txtTotal.setBounds(120, 200, 150, 25);
        studentPanel.add(lblTotal);
        studentPanel.add(txtTotal);

        JLabel lblAverage = new JLabel("Average:");
        lblAverage.setBounds(20, 240, 100, 20);
        JTextField txtAverage = new JTextField();
        txtAverage.setBounds(120, 240, 150, 25);
        studentPanel.add(lblAverage);
        studentPanel.add(txtAverage);

        JLabel lblRank = new JLabel("Ranking:");
        lblRank.setBounds(20, 280, 100, 20);
        JTextField txtRank = new JTextField();
        txtRank.setBounds(120, 280, 150, 25);
        studentPanel.add(lblRank);
        studentPanel.add(txtRank);

        // Grades display area
        JTextArea txtGradeDisplay = new JTextArea();
        JScrollPane gradeScroll = new JScrollPane(txtGradeDisplay);
        gradeScroll.setBounds(20, 30, 240, 300);
        gradePanel.add(gradeScroll);

        // Table for results
        String[] columns = {"ID", "Course", "Maths", "English", "Biology", "Computing", "Chemistry", "Physics", "Add Maths", "Business", "Total", "Average", "Ranking"};
        DefaultTableModel model = new DefaultTableModel(columns, 0);
        JTable resultTable = new JTable(model);
        JScrollPane tableScroll = new JScrollPane(resultTable);
        tableScroll.setBounds(10, 380, 860, 200);
        frame.add(tableScroll, BorderLayout.SOUTH);

        // Button panel
        JPanel buttonPanel = new JPanel();
        JButton btnRank = new JButton("Rank");
        JButton btnTranscript = new JButton("Print Transcript");
        JButton btnDelete = new JButton("Delete");
        JButton btnReset = new JButton("Reset");
        JButton btnExit = new JButton("Exit");

        // Add buttons to buttonPanel
        buttonPanel.add(btnRank);
        buttonPanel.add(btnTranscript);
        buttonPanel.add(btnDelete);
        buttonPanel.add(btnReset);
        buttonPanel.add(btnExit);
        frame.add(buttonPanel, BorderLayout.SOUTH);

        // Action for "Rank" button
        btnRank.addActionListener(e -> {
            try {
                double totalScore = 0;
                for (JTextField field : subjectFields) {
                    totalScore += Double.parseDouble(field.getText());
                }
                double average = totalScore / subjectFields.length;
                txtTotal.setText(String.valueOf(totalScore));
                txtAverage.setText(String.valueOf(average));

                // Simple ranking logic based on average score
                if (average >= 80) txtRank.setText("A");
                else if (average >= 60) txtRank.setText("B");
                else if (average >= 50) txtRank.setText("C");
                else txtRank.setText("D");

                // Add the results to the table
                Object[] row = new Object[13];
                row[0] = txtID.getText();
                row[1] = courseComboBox.getSelectedItem();
                for (int i = 0; i < subjectFields.length; i++) {
                    row[i + 2] = subjectFields[i].getText();
                }
                row[10] = txtTotal.getText();
                row[11] = txtAverage.getText();
                row[12] = txtRank.getText();
                model.addRow(row);
            } catch (NumberFormatException ex) {
                JOptionPane.showMessageDialog(frame, "Invalid input. Please check the subject marks.");
            }
        });

        // Reset button action
        btnReset.addActionListener(e -> {
            txtID.setText("");
            txtFirstName.setText("");
            txtLastName.setText("");
            courseComboBox.setSelectedIndex(0);
            for (JTextField field : subjectFields) {
                field.setText("");
            }
            txtTotal.setText("");
            txtAverage.setText("");
            txtRank.setText("");
        });

        // Exit button action
        btnExit.addActionListener(e -> System.exit(0));

        // Print Transcript action
        btnTranscript.addActionListener(e -> {
            int row = resultTable.getSelectedRow();
            if (row == -1) {
                JOptionPane.showMessageDialog(frame, "Please select a student.");
                return;
            }

            String studentID = resultTable.getValueAt(row, 0).toString();
            String firstName = txtFirstName.getText();
            String lastName = txtLastName.getText();
            String course = resultTable.getValueAt(row, 1).toString();
            String[] subjectMarks = new String[8];
            for (int i = 0; i < 8; i++) {
                subjectMarks[i] = resultTable.getValueAt(row, i + 2).toString();
            }
            String total = resultTable.getValueAt(row, 10).toString();
            String average = resultTable.getValueAt(row, 11).toString();
            String rank = resultTable.getValueAt(row, 12).toString();

            String transcript = String.format("Student Transcript:\n\nName: %s %s\nID: %s\nCourse: %s\n\nSubjects:\n", firstName, lastName, studentID, course);
            for (int i = 0; i < subjectMarks.length; i++) {
                transcript += subjects[i] + ": " + subjectMarks[i] + "\n";
            }
            transcript += String.format("\nTotal: %s\nAverage: %s\nRanking: %s", total, average, rank);

            // Print the transcript
            try {
                PrinterJob printerJob = PrinterJob.getPrinterJob();
                String finalTranscript = transcript;
                printerJob.setPrintable(new Printable() {
                    public int print(Graphics graphics, PageFormat pageFormat, int pageIndex) throws PrinterException {
                        if (pageIndex == 0) {
                            graphics.drawString(finalTranscript, 100, 100);
                            return Printable.PAGE_EXISTS;
                        }
                        return Printable.NO_SUCH_PAGE;
                    }
                });
                if (printerJob.printDialog()) {
                    printerJob.print();
                }
            } catch (PrinterException ex) {
                JOptionPane.showMessageDialog(frame, "Error printing the transcript.");
            }
        });

        // Deleting a row action
        btnDelete.addActionListener(e -> {
            int row = resultTable.getSelectedRow();
            if (row != -1) {
                model.removeRow(row);
            } else {
                JOptionPane.showMessageDialog(frame, "Please select a row to delete.");
            }
        });

        frame.setVisible(true);
    }
}
