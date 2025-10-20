def convert(smileys):
    smileys = smileys.replace(':)','🙂')
    smileys = smileys.replace(':(','🙁')

    return smileys

def main():
    smiley = input("")
    smiley2 = convert(smiley)
    print(smiley2)

main()
