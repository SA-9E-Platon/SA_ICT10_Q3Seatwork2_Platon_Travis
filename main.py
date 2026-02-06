# Seatwork 2 - Second Quarter
from pyscript import display, document


def intrams_checker(e):
    document.getElementById('output').innerHTML = ' '
    document.getElementById('image').innerHTML = ' '

    reg = document.querySelector('input[name="registration"]:checked')
    clr = document.querySelector('input[name="clearance"]:checked')

    if reg is None or clr is None:
        display(
            'Please select registration and medical clearance.',
            target='output'
        )
        return

    registration = reg.value
    clearance = clr.value
    grade_level = int(document.getElementById('level').value)
    section = document.getElementById('section').value

    if registration != 'registered':
        display(
            'Not eligible: student is not registered for Intrams. '
            'Ask your PE teacher regarding the online registration.',
            target='output'
        )

    elif clearance != 'cleared':
        display(
            'Not eligible: medical clearance required. '
            'Go to the clinic and secure your clearance.',
            target='output'
        )

    elif section == 'emerald' and (grade_level == 7 or grade_level == 10):
        display(
            'Congratulations! You are part of the Emerald Green Hornets!',
            target='output'
        )
        document.getElementById("image").innerHTML = (
            '<img src="green hornets.jpg" width="200">'
        )

    elif section == 'emerald' and grade_level == 8:
        display(
            'Congratulations! You are part of the Emerald Red Bulldogs!',
            target='output'
        )
        document.getElementById("image").innerHTML = (
            '<img src="red bulldogs.jpg" width="200">'
        )

    elif section == 'ruby' and (grade_level == 7 or grade_level == 10):
        display(
            'Congratulations! You are part of the Ruby Yellow Tigers!',
            target='output'
        )
        document.getElementById("image").innerHTML = (
            '<img src="yellow tigers.jpg" width="200">'
        )

    elif section == 'ruby' and grade_level == 8:
        display(
            'Congratulations! You are part of the Ruby Blue Bears!',
            target='output'
        )
        document.getElementById("image").innerHTML = (
            '<img src="blue bears.jpg" width="200">'
        )

    else:
        display(
            'Congratulations! You are part of the Intrams Team!',
            target='output'
        )
