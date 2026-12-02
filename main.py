import engine
import ui


def main():
    engine.start_backup()  # redundant, কিন্তু safe

    try:
        ui.menu()
    except KeyboardInterrupt:
        engine.stop_backup()
        print(ui.RESET + "\n[ STOPPED ]")


if __name__ == "__main__":
    main()
